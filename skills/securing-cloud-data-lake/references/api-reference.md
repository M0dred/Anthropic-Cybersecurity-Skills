# API Reference - Securing Cloud Data Lake

## S3

```bash
aws s3api get-public-access-block --bucket $BUCKET
aws s3api get-bucket-encryption --bucket $BUCKET
aws s3api get-bucket-policy --bucket $BUCKET
```

## GCS

```bash
gsutil iam get gs://$BUCKET
gcloud storage buckets describe gs://$BUCKET --format='value(iamConfiguration)'
```

## ADLS Gen2

```bash
az storage account show -n $ACCOUNT -g $RG --query '{https:enableHttpsTrafficOnly,public:allowBlobPublicAccess,minTls:minimumTlsVersion}'
```
