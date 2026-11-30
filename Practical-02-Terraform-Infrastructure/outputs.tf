output "container_names" {
  description = "Names of provisioned containers"
  value       = docker_container.nginx[*].name
}

output "web_urls" {
  description = "URLs for accessing the Nginx containers"
  value = [
    for index in range(var.replica_count) :
    "http://localhost:${var.starting_host_port + index}"
  ]
}
