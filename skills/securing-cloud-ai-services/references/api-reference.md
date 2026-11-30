# API Reference - Securing Cloud Ai Services

## AWS Bedrock

```bash
# List model invocation logging
aws bedrock get-model-invocation-logging-configuration

# Check guardrails
aws bedrock list-guardrails
```

## Azure OpenAI

```bash
az cognitiveservices account show -n $ACCOUNT -g $RG --query '{networkAcls:properties.networkAcls,public:properties.publicNetworkAccess}'
```

## GCP Vertex AI

```bash
gcloud ai endpoints list --region us-central1
gcloud ai endpoints describe $ENDPOINT --region us-central1 --format='value(network)'
```
