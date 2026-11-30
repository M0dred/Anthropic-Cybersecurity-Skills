terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}


# Verified Access Instance

resource "aws_verifiedaccess_instance" "main" {
  description = "Production Zero Trust Access"
  tags = {
    Environment = "production"
    ManagedBy   = "terraform"
  }
}

resource "aws_verifiedaccess_trust_provider" "okta_identity" {
  policy_reference_name = "okta"
  trust_provider_type   = "user"
  description           = "okta-identity trust provider"
}

resource "aws_verifiedaccess_instance_trust_provider_attachment" "okta_identity" {
  verifiedaccess_instance_id       = aws_verifiedaccess_instance.main.id
  verifiedaccess_trust_provider_id = aws_verifiedaccess_trust_provider.okta_identity.id
}

resource "aws_verifiedaccess_trust_provider" "crowdstrike_device" {
  policy_reference_name = "crowdstrike"
  trust_provider_type   = "device"
  description           = "crowdstrike-device trust provider"
}

resource "aws_verifiedaccess_instance_trust_provider_attachment" "crowdstrike_device" {
  verifiedaccess_instance_id       = aws_verifiedaccess_instance.main.id
  verifiedaccess_trust_provider_id = aws_verifiedaccess_trust_provider.crowdstrike_device.id
}

resource "aws_verifiedaccess_group" "web_apps" {
  verifiedaccess_instance_id = aws_verifiedaccess_instance.main.id
  description                = "Production Web Applications"

  policy_document = <<-CEDAR
    permit(principal, action, resource)
when {
    context.okta.groups.contains("production-access") &&
    context.crowdstrike.assessment.overall > 50
};

forbid(principal, action, resource)
when {
    !context.crowdstrike.assessment.sensor_config.status == "active"
};
  CEDAR
}

resource "aws_verifiedaccess_endpoint" "internal_app" {
  verified_access_group_id = aws_verifiedaccess_group.web_apps.id
  endpoint_type            = "load-balancer"
  attachment_type          = "vpc"
  application_domain       = "app.internal.company.com"
  description              = "internal-app"
}

resource "aws_verifiedaccess_endpoint" "admin_portal" {
  verified_access_group_id = aws_verifiedaccess_group.web_apps.id
  endpoint_type            = "load-balancer"
  attachment_type          = "vpc"
  application_domain       = "admin.internal.company.com"
  description              = "admin-portal"

  policy_document = <<-CEDAR
    permit(principal, action, resource)
when {
    context.okta.groups.contains("platform-admins") &&
    context.crowdstrike.assessment.overall > 90 &&
    context.okta.email.endsWith("@company.com")
};
  CEDAR
}