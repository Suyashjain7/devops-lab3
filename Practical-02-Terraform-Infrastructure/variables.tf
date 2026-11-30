variable "replica_count" {
  description = "Number of Nginx containers"
  type        = number
  default     = 3

  validation {
    condition     = var.replica_count >= 1 && var.replica_count <= 5 && floor(var.replica_count) == var.replica_count
    error_message = "Replica count must be a whole number between 1 and 5."
  }
}

variable "starting_host_port" {
  description = "First host port for Nginx"
  type        = number
  default     = 8081
}
