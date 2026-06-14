# Sample Input and Output

## Sample input

```json
{
  "caseId": "BKG-10291",
  "customer": "OceanEdge Logistics",
  "customerTier": "Gold",
  "emailCount": 3,
  "sentiment": "negative",
  "lastResponseHours": 32,
  "ticketAgeHours": 56,
  "delayDays": 4,
  "slaBreachHours": 8,
  "ownerAssigned": false,
  "sourceSystems": ["Outlook", "ERP", "Ticketing"],
  "latestEvent": "Customer sent third follow-up asking for immediate update on delayed shipment.",
  "businessImpact": "Potential customer escalation and SLA breach",
  "previousRiskScore": 58
}
```

## Expected output summary

```json
{
  "caseId": "BKG-10291",
  "customer": "OceanEdge Logistics",
  "riskScore": 87,
  "riskLevel": "High",
  "confidence": 89,
  "dataCompleteness": 100,
  "alertRequired": true,
  "humanApprovalRequired": true,
  "recommendation": "Assign an accountable owner immediately, send a reviewed customer update, and monitor the case until the risk falls below Medium."
}
```

Full generated outputs are available in:

```text
backend/app/data/expected_outputs.json
```
