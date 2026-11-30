# DevOps Lab 3 – Monitoring, Logging & DevSecOps

Practical work for the DevOps Lab 3 course, covering infrastructure automation, centralized logging, CI/CD security, application monitoring, feature flags and automated testing.

## Practicals

| Practical | Topic | Main tools |
|---|---|---|
| 01 | Ansible Infrastructure Automation | Ansible |
| 02 | Terraform Infrastructure | Terraform |
| 03 | Centralized Logging with ELK | Elasticsearch, Logstash, Kibana, Docker Compose |
| 04 | DevSecOps CI/CD Security Pipeline | Jenkins, Trivy, Python |
| 05 | Prometheus and Grafana Monitoring | Prometheus, Grafana, Flask, Docker Compose |
| 06 | Feature Flags and Testing | Flask, pytest, Selenium, Locust |
| 07 | Monitoring, Logging and DevSecOps Report | ELK, Prometheus, Grafana, Jenkins, Trivy |

## Repository structure

Each practical is maintained in its own directory:

- `Practical-01-Ansible-Infrastructure-Automation/`
- `Practical-02-Terraform-Infrastructure/`
- `Practical-03-Centralized-Logging-ELK/`
- `Practical-04-DevSecOps-CI-CD/`
- `Practical-05-Prometheus-Grafana-Monitoring/`
- `Practical-06-Feature-Flags-Testing/`

Practical folders include the relevant application/configuration files and available terminal outputs, reports and screenshots.

## Implementation highlights

### Centralized logging
Nginx access logs are processed by Logstash, indexed in Elasticsearch and explored in Kibana. The captured Kibana dashboard includes record count, HTTP response distribution, request method, client IP and event activity visualizations.

### DevSecOps pipeline
A Jenkins pipeline runs Trivy dependency scanning and an application build check. The recorded first scan identified CVE-2018-18074 in `requests` 2.19.1. The dependency was updated to 2.34.2 and the recorded clean rescan reported zero vulnerabilities for `requirements.txt`.

### Application monitoring
Prometheus scrapes metrics from the demo Flask application. Grafana visualizes total HTTP requests, requests by endpoint, HTTP status codes, request rate and average response time. The captured metrics include 41 HTTP requests: 20 to `/`, 20 to `/health` and 1 to `/favicon.ico`.

### Feature flags and automated testing
A Flask demonstration application uses the `FEATURE_NEW_DASHBOARD` environment variable to switch between the classic and new dashboard. pytest covers feature-flag states and API endpoints; Selenium verifies the browser UI and API behaviour. Locust is used for load testing.

## Technology stack

Ansible · Terraform · Docker · Docker Compose · Elasticsearch · Logstash · Kibana · Jenkins · Trivy · Prometheus · Grafana · Python · Flask · pytest · Selenium · Locust

## Running a practical

Open its practical directory and review the included configuration before running it. For Docker Compose practicals:

```bash
docker compose up -d
docker compose ps
```

Stop services when finished:

```bash
docker compose down
```

## Author

**Suyash Jain**  
B.Tech – Computer Science and Engineering
