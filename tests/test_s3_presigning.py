from urllib.parse import parse_qs, urlsplit

import pytest

from app.infrastructure.storage.service import SpacesStorageProvider


@pytest.mark.asyncio
async def test_download_uses_path_style_sigv4_with_content_disposition():
    storage = SpacesStorageProvider(
        bucket="student-knowledge-hub",
        region="us-east-1",
        endpoint_url="https://s3.example.test",
        access_key_id="example-access-key",
        secret_access_key="example-secret-key",
        presigned_expiry_seconds=60,
    )

    download = await storage.resolve_for_download("materials/sample.pdf", filename="example.pdf")
    url = urlsplit(download.redirect_url)
    query = parse_qs(url.query)

    assert url.netloc == "s3.example.test"
    assert url.path == "/student-knowledge-hub/materials/sample.pdf"
    assert query["X-Amz-Algorithm"] == ["AWS4-HMAC-SHA256"]
    assert query["response-content-disposition"] == ["attachment; filename*=UTF-8''example.pdf"]
