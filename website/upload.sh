#!/bin/bash
# Build the web site and copy it to its S3 bucket, then clear CloudFront's cache.
#
# The names are not kept here, because this repository is public. Set:
#
#   DITD_SITE_BUCKET        the S3 bucket
#   DITD_SITE_DISTRIBUTION  the CloudFront distribution's id
#
# The AWS credentials are the ones which the aws command uses. Files in the
# bucket which are not part of the site are deleted.

set -eu

cd "$(dirname "$0")"

for name in DITD_SITE_BUCKET DITD_SITE_DISTRIBUTION; do
    if [ -z "${!name:-}" ]; then
        echo "Set $name before uploading (see the start of this script)" >&2
        exit 1
    fi
done

python3 build.py
echo "Copying the site to S3"
aws s3 sync output/ "s3://$DITD_SITE_BUCKET/" --delete --exclude .ditd-site --no-progress
echo "Clearing CloudFront's cache, which can take a few minutes"
invalidation=$(aws cloudfront create-invalidation --distribution-id "$DITD_SITE_DISTRIBUTION" \
    --paths '/*' --query 'Invalidation.Id' --output text)
if ! aws cloudfront wait invalidation-completed --distribution-id "$DITD_SITE_DISTRIBUTION" \
    --id "$invalidation"; then
    echo "The site was uploaded, but CloudFront may still be serving old pages" >&2
    exit 1
fi
echo "Site uploaded, and live"
