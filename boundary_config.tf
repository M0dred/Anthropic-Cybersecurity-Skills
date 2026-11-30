terraform {
  required_providers {
    boundary = {
      source  = "hashicorp/boundary"
      version = "~> 1.1"
    }
  }
}

provider "boundary" {
  addr             = "https://boundary.example.com:9200"
  recovery_kms_hcl = file("recovery_kms.hcl")
}

# Scopes

resource "boundary_scope" "production_org" {
  scope_id                 = "global"
  name                     = "production-org"
  description              = "Production Organization"
  auto_create_admin_role   = true
  auto_create_default_role = true
}


resource "boundary_scope" "production" {
  name                     = "production"
  description              = "Production Infrastructure"
  scope_id                 = boundary_scope.production_org.id
  auto_create_admin_role   = true
  auto_create_default_role = true
}

# Targets

resource "boundary_target" "ssh_web_servers" {
  name         = "ssh-web-servers"
  description  = "SSH to production web servers"
  type         = "ssh"
  scope_id     = boundary_scope.production.id
  default_port = 22

  session_max_seconds      = 3600
  session_connection_limit = -1
  enable_session_recording = true
  storage_bucket_id        = boundary_storage_bucket.sessions.id
  injected_application_credential_source_ids = [
    boundary_credential_library_vault_ssh_certificate.ssh_web_servers_cert.id
  ]
}


resource "boundary_target" "postgres_production" {
  name         = "postgres-production"
  description  = "Production PostgreSQL"
  type         = "tcp"
  scope_id     = boundary_scope.production.id
  default_port = 5432

  session_max_seconds      = 1800
  session_connection_limit = -1
  brokered_credential_source_ids = [
    boundary_credential_library_vault.postgres_production_creds.id
  ]
}


resource "boundary_target" "redis_cache" {
  name         = "redis-cache"
  description  = "Production Redis cache"
  type         = "tcp"
  scope_id     = boundary_scope.production.id
  default_port = 6379

  session_max_seconds      = 900
  session_connection_limit = -1
}

# Roles

resource "boundary_role" "sre_full_access" {
  name          = "sre-full-access"
  description   = "SRE team full production access"
  scope_id      = boundary_scope.production.id
  grant_strings = [
    "ids=*;type=target;actions=list,read,authorize-session",
    "ids=*;type=session;actions=list,read,cancel"
  ]
  principal_ids = [
    boundary_managed_group.sre_team.id
  ]
}


resource "boundary_role" "dev_readonly" {
  name          = "dev-readonly"
  description   = "Dev team read-only access"
  scope_id      = boundary_scope.production.id
  grant_strings = [
    "ids=*;type=target;actions=list,read"
  ]
  principal_ids = [
    boundary_managed_group.dev_team.id
  ]
}
