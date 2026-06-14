# End-to-End Implementation Checklist

## Local MVP

- [ ] Unzip package
- [ ] Run `cd backend`
- [ ] Create virtual environment
- [ ] Install requirements
- [ ] Run tests
- [ ] Start backend
- [ ] Open `/dashboard`
- [ ] Reset demo state
- [ ] Run monitoring cycle
- [ ] Confirm two alerts generated
- [ ] Approve one action
- [ ] Check audit logs

## Microsoft 365 Agent

- [ ] Install Microsoft 365 Agents Toolkit
- [ ] Create agent project
- [ ] Add Sentinel AI instructions
- [ ] Add OpenAPI action contract
- [ ] Point OpenAPI server to deployed backend
- [ ] Test commands in Teams/M365

## Azure

- [ ] Create Azure resource group
- [ ] Deploy backend to Azure App Service
- [ ] Configure startup command
- [ ] Configure app settings
- [ ] Enable Application Insights
- [ ] Add Key Vault for secrets
- [ ] Test public `/health`
- [ ] Test public `/dashboard`

## Security

- [ ] Create Entra app registration
- [ ] Define app roles
- [ ] Assign users/groups
- [ ] Validate token in backend
- [ ] Replace role query parameters with token claims

## Real-time production

- [ ] Create Graph subscription
- [ ] Validate `/api/graph/webhook`
- [ ] Store subscription IDs and expiration
- [ ] Add renewal job
- [ ] Add Graph delta-query fallback
- [ ] Store delta links
- [ ] Add alert retry queue

## Final submission

- [ ] README polished
- [ ] Architecture diagram added
- [ ] Demo video recorded
- [ ] GitHub repo public
- [ ] Security and responsible AI documented
