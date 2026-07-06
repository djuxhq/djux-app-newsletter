# Djux App: Newsletter

Subscribers, mailing lists, and export-ready metadata.

## Install

Add `newsletter` to `INSTALLED_APPS`, include `newsletter.urls`,
and run migrations.

```python
INSTALLED_APPS += ["newsletter"]
urlpatterns += [path("api/newsletter/", include("newsletter.urls"))]
```

## API

- `GET /api/newsletter/newsletter/` - list records
- `POST /api/newsletter/newsletter/` - create a record
- `GET /api/newsletter/newsletter/<slug>/` - retrieve a record
- `PUT/PATCH /api/newsletter/newsletter/<slug>/` - update a record
- `DELETE /api/newsletter/newsletter/<slug>/` - delete a record

The primary model is `NewsletterSubscriber`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
