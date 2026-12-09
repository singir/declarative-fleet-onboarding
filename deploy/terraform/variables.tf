variable "cluster_name" {
  description = "Target fleet cluster identifier"
  type        = string
  default     = "edge-fleet"
}

variable "node_count" {
  description = "Number of worker/control nodes to provision"
  type        = number
  default     = 3

  validation {
    condition     = var.node_count >= 1 && var.node_count <= 20
    error_message = "node_count must be between 1 and 20."
  }
}

variable "environment" {
  description = "Deployment environment label"
  type        = string
  default     = "production"
}
