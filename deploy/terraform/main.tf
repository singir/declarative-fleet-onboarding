terraform {
  required_version = ">= 1.6.0"
}

variable "cluster_name" {
  type    = string
  default = "edge-fleet"
}

variable "node_count" {
  type    = number
  default = 3
}

output "bootstrap_summary" {
  value = "Provisioning ${var.node_count} hardened nodes for ${var.cluster_name}"
}
