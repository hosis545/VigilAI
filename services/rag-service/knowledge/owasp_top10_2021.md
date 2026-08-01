# OWASP Top 10 (2021) — résumé pour RAG VigilAI

Source: https://owasp.org/Top10/

1. **A01 Broken Access Control** — Contournement d'autorisations.
2. **A02 Cryptographic Failures** — Données sensibles mal protégées.
3. **A03 Injection** — SQLi, command injection, XSS liée.
4. **A04 Insecure Design** — Manques de contrôles dès la conception.
5. **A05 Security Misconfiguration** — Defaults dangereux, headers absents.
6. **A06 Vulnerable Components** — Dépendances non patchées.
7. **A07 Identification & Authentication Failures** — Auth faible, session.
8. **A08 Software & Data Integrity Failures** — CI/CD, updates non signés.
9. **A09 Security Logging & Monitoring Failures** — Détection tardive.
10. **A10 SSRF** — Requêtes serveur vers ressources internes.

## Prompt hint for LLM triage
Quand une alerte web/app apparaît, mapper vers OWASP Top 10 + MITRE ATT&CK, puis proposer containment minimal-risk.
