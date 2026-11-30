resource "docker_image" "nginx" {
  name         = "nginx:alpine"
  keep_locally = true
}

resource "docker_container" "nginx" {
  count = var.replica_count

  name  = "lab3-terraform-nginx-${count.index + 1}"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.starting_host_port + count.index
  }

  labels {
    label = "managed-by"
    value = "terraform"
  }
}
