@description('Base name for Sentinel AI resources')
param baseName string = 'sentinel-ai'

@description('Azure location')
param location string = resourceGroup().location

resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: '${baseName}-plan'
  location: location
  sku: {
    name: 'B1'
    tier: 'Basic'
  }
  kind: 'linux'
  properties: {
    reserved: true
  }
}

resource webapp 'Microsoft.Web/sites@2023-12-01' = {
  name: '${baseName}-api'
  location: location
  kind: 'app,linux'
  properties: {
    serverFarmId: plan.id
    siteConfig: {
      linuxFxVersion: 'PYTHON|3.12'
      appCommandLine: 'uvicorn main:app --host 0.0.0.0 --port 8000'
      appSettings: [
        { name: 'APP_ENV'; value: 'prod' }
        { name: 'SENTINEL_MODE'; value: 'mock' }
      ]
    }
  }
  identity: {
    type: 'SystemAssigned'
  }
}

resource keyvault 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: '${baseName}-kv'
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard'
    }
    enableRbacAuthorization: true
  }
}

output backendUrl string = 'https://${webapp.properties.defaultHostName}'
output keyVaultName string = keyvault.name
