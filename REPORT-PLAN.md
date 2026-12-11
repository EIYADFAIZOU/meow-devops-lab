# ESOF401 Final Assignment — report worksheet

Use the instructor's official cover. Suggested filename: Name_Surname_StudentID_ESOF401_Final.docx. Target 10–15 pages excluding cover and appendices. Write the final report in your own words after reproducing the work. The outline below is not a completed report.

| Section | Suggested pages | Evidence / writing task |
|---|---:|---|
| 1. Introduction and objective | 1 | What the project demonstrates; distinguish local runtime and CI from public production hosting. |
| 2. Application and repository | 1 | Public GitHub URL, routes, JSON logs, tests, README, student ID shown in application or tool. |
| 3. Architecture | 1 | Diagram showing code, image, requests, metrics, logs and component connections. |
| 4. Packaging: Docker | 2 | Explain key Dockerfile and Compose lines in your own words; capture running services and health endpoint. |
| 5. Deployment/CI: GitHub Actions | 2 | Explain triggers, build, test and package; actual green workflow screenshot. |
| 6. Monitoring: Prometheus and Grafana | 2 | Explain scrape target, interval, datasource, queries and at least two panels; screenshots after traffic. |
| 7. End-to-end demonstration | 2 | Actual normal and error requests; show changes in metrics; record test results and logs. |
| 8. Tool choice justification | 1 | Compare each chosen tool to an alternative in the same phase, 2–3 sentences per choice. |
| 9. Problems, lessons and reproducibility | 1 | Document actual problems and fixes, how a reader can start the system from README, any limitations and assistance. |
| 10. Conclusion | 1 | Summarize actual verified outcomes, remaining limitations and improvements. |

Total suggested body: 14 pages. Optional fourth phase: include only if implemented and verified. Do not invent errors, numbers, screenshots, deployment results, or claim a tool has run when it has not.

## AI assistance disclosure — adapt to actual use
A truthful starting statement: "I used ChatGPT to generate an initial educational example and to understand and troubleshoot the selected DevOps tools. I reviewed, adapted and tested the configuration files myself [only if true]." Follow any instructor restrictions; the assignment requires students to write and explain their own configurations, so use the starter as a reference and recreate/adapt the configuration yourself. If unsure whether generated starter files are acceptable, consult the instructor before submission.

## Evidence checklist
- [ ] Public repository link and README
- [ ] Student name/ID visible in application or tool screenshots
- [ ] Tests actually passed
- [ ] Docker Compose actually started
- [ ] GitHub Actions actual successful pipeline
- [ ] Prometheus target UP
- [ ] Grafana panels populated from generated traffic
- [ ] JSON log levels and normal/error requests shown
- [ ] Key configuration lines explained in own words
- [ ] Tool choices compared to alternatives
- [ ] Actual problems and lessons, AI disclosure, report filename and official cover
