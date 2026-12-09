output "bootstrap_summary" {
  description = "Summary of converged fleet topology"
  value       = "Provisioning ${var.node_count} hardened nodes for ${var.cluster_name} (${var.environment})"
}

output "node_labels" {
  description = "Standardized labels applied during onboarding"
  value = {
    cluster     = var.cluster_name
    environment = var.environment
    managed_by  = "terraform-ansible"
  }
}
