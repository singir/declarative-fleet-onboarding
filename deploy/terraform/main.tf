terraform {
  required_version = ">= 1.6.0"
}

locals {
  common_tags = {
    Project     = var.cluster_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}
