# Practical 07 – Monitoring, Logging and DevSecOps Report

## 1. Objective

Integrate infrastructure automation, centralized logging, security scanning and application monitoring into a documented DevOps workflow.

## 2. Centralized Logging – ELK

- Nginx access logs were collected through Logstash and indexed in Elasticsearch.
- Kibana Discover used the `nginx-logs-*` data view.
- The captured Discover view contained 10 log documents.
- The Kibana dashboard displayed record count, HTTP response distribution, request methods, client IP distribution and log activity over time.
- Observed response distribution in the captured dashboard: HTTP 200 – 6, HTTP 302 – 2, HTTP 404 – 2.
- Observed methods: GET – 8, POST – 2.

## 3. DevSecOps – Jenkins and Trivy

- Trivy dependency scanning was integrated into a Jenkins CI/CD pipeline.
- The initial scan identified CVE-2018-18074 in the `requests` dependency.
- The dependency was updated from version 2.19.1 to 2.34.2.
- The recorded clean rescan reported zero vulnerabilities for `requirements.txt`.
- The pipeline summary recorded the first build as blocked and the second build as successful, with the application build check passed.

## 4. Monitoring – Prometheus and Grafana

- Prometheus scraped metrics from the demo Flask application and its own service.
- The application exposed `demo_app_http_requests_total` and request-duration histogram metrics.
- The captured application metric total was 41 requests.
- Endpoint counts shown in the captured metrics: `/` – 20, `/health` – 20, `/favicon.ico` – 1.
- The Grafana dashboard contained five panels: Total HTTP Requests, Requests by Endpoint, HTTP Status Codes, Request Rate and Average Response Time.

## 5. Conclusion

The practical demonstrated centralized collection and visualization of application logs, automated dependency vulnerability scanning in CI/CD, and metrics-based monitoring through Prometheus and Grafana.
