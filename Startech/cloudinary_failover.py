"""Primary/secondary Cloudinary uploads with bounded retry and failover.

Credentials are supplied per upload operation; this avoids changing the SDK's
process-wide configuration and keeps concurrent Django requests isolated.
"""
import os
import time

import requests
import cloudinary.uploader
from cloudinary.exceptions import Error as CloudinaryError
from django.core.exceptions import ImproperlyConfigured


RETRYABLE_HTTP_CODES = {408, 420, 429, 500, 502, 503, 504}
QUOTA_TERMS = (
    "quota", "storage limit", "bandwidth limit", "usage limit",
    "resource limit", "credits exhausted", "plan limit",
)


def _account(prefix, label):
    values = {
        "cloud_name": os.getenv(f"{prefix}_CLOUD_NAME", "").strip(),
        "api_key": os.getenv(f"{prefix}_API_KEY", "").strip(),
        "api_secret": os.getenv(f"{prefix}_API_SECRET", "").strip(),
        "secure": True,
        "cloud_account": label,
    }
    return values


def _is_configured(account):
    return all(account.get(key) for key in ("cloud_name", "api_key", "api_secret"))


def _error_status(exc):
    status = getattr(exc, "http_code", None)
    if status is None:
        status = getattr(getattr(exc, "response", None), "status_code", None)
    return status


def _is_quota_error(exc):
    message = str(exc).lower()
    return any(term in message for term in QUOTA_TERMS)


def _is_retryable(exc):
    message = str(exc).lower()
    network_message = any(term in message for term in (
        "timed out", "timeout", "connection reset", "connection aborted",
        "connection error", "temporarily unavailable", "max retries exceeded",
    ))
    return (
        isinstance(exc, (requests.exceptions.Timeout, requests.exceptions.ConnectionError))
        or _error_status(exc) in RETRYABLE_HTTP_CODES
        or network_message
    )


def upload_media(file_obj, resource_type="auto", folder=None, **options):
    """Upload to primary; use secondary for quota or transient primary failures.

    A transient primary failure is retried once before failover. Invalid files,
    invalid credentials, and other non-retryable errors are raised immediately.
    """
    primary = _account("CLOUDINARY_PRIMARY", "primary")
    secondary = _account("CLOUDINARY_SECONDARY", "secondary")
    if not _is_configured(primary):
        raise ImproperlyConfigured("Primary Cloudinary credentials are incomplete.")

    upload_options = dict(options)
    upload_options["resource_type"] = resource_type
    if folder:
        upload_options["folder"] = folder

    for attempt in range(2):
        try:
            if hasattr(file_obj, "seek"):
                file_obj.seek(0)
            result = cloudinary.uploader.upload(
                file_obj,
                cloud_name=primary["cloud_name"],
                api_key=primary["api_key"],
                api_secret=primary["api_secret"],
                secure=True,
                **upload_options,
            )
            result["cloud_name"] = primary["cloud_name"]
            result["cloud_account"] = "primary"
            return result
        except (CloudinaryError, requests.exceptions.RequestException) as exc:
            if _is_quota_error(exc):
                break
            if _is_retryable(exc):
                if attempt == 0:
                    time.sleep(0.75)
                    continue
                break
            raise

    if not _is_configured(secondary):
        raise ImproperlyConfigured(
            "Primary Cloudinary could not accept the upload and secondary credentials are incomplete."
        )
    if hasattr(file_obj, "seek"):
        file_obj.seek(0)
    try:
        result = cloudinary.uploader.upload(
            file_obj,
            cloud_name=secondary["cloud_name"],
            api_key=secondary["api_key"],
            api_secret=secondary["api_secret"],
            secure=True,
            **upload_options,
        )
    except (CloudinaryError, requests.exceptions.RequestException):
        raise
    result["cloud_name"] = secondary["cloud_name"]
    result["cloud_account"] = "secondary"
    return result
