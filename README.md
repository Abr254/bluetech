
applications and libraries 
    django.contrib.admin
    django.contrib.auth
    django.contrib.contenttypes
    django.contrib.sessions
    django.contrib.messages
    django.contrib.staticfiles
    cloudinary library for cloud resources 
    video=> for only video file posts
    regis=> for authentication, and registration of New users(homepage, registration page, login page)
    files=> file upload,(pdfs, word, Excel)
    social=> for media files, text messages code(msg,img, vid)
    pdf(file upload)
## Dual Cloudinary configuration (primary + automatic fallback)

Set these environment variables in the deployment environment (or in a local
`.env` file loaded by your process manager). Do not commit real credentials:

```env
CLOUDINARY_PRIMARY_CLOUD_NAME=your_primary_cloud_name
CLOUDINARY_PRIMARY_API_KEY=your_primary_api_key
CLOUDINARY_PRIMARY_API_SECRET=your_primary_api_secret
CLOUDINARY_SECONDARY_CLOUD_NAME=your_secondary_cloud_name
CLOUDINARY_SECONDARY_API_KEY=your_secondary_api_key
CLOUDINARY_SECONDARY_API_SECRET=your_secondary_api_secret
```

New document, post media, video-admin, and social-chat uploads try the primary
account first. A quota response switches directly to the secondary account. A
transient connection/server failure is retried once on primary, then falls back
to secondary. Invalid credentials and invalid upload requests are reported
rather than silently masked by fallback. Each new asset records its cloud name,
public ID, resource type (where applicable), and delivery URL. Existing
Cloudinary fields/URLs are retained for backwards compatibility.

After deploying, run:

```bash
python manage.py migrate
```

Both Cloudinary accounts must be configured before uploads are enabled.
