@description('Azure region')
param location string = resourceGroup().location

@description('Globally unique App Service name')
param appName string

@description('App Service plan SKU')
param sku string = 'B1'

var planName = '${appName}-plan'
var insightsName = '${appName}-appi'
var keyVaultName = take(replace('${appName}-kv', '-', ''), 24)

resource plan 'Microsoft.Web/serverfarms@2023-12-01' = {
  name: planName
  location: location
  sku: {
    name: sku
  }
  kind: 'linux'
  properties: {
    reserved: true
  }
}

resource insights 'Microsoft.Insights/components@2020-02-02' = {
  name: insightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
  }
}

resource app 'Microsoft.Web/sites@2023-12-01' = {
  name: appName
  location: location
  kind: 'app,linux'
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: plan.id
    siteConfig: {
      linuxFxVersion: 'PYTHON|3.12'
      appCommandLine: 'gunicorn -w 2 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000'
      appSettings: [
        { name: 'ENVIRONMENT'; value: 'production' }
        { name: 'APP_VERSION'; value: '0.3.0' }
        { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING'; value: insights.properties.ConnectionString }
      ]
    }
    httpsOnly: true
  }
}

resource keyVault 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: subscription().tenantId
    sku: {
      family: 'A'
      name: 'standard'
    }
    enableRbacAuthorization: true
    enabledForTemplateDeployment: true
  }
}

output backendUrl string = 'https://${app.properties.defaultHostName}'
output dashboardUrl string = 'https://${app.properties.defaultHostName}/dashboard'
output keyVaultResourceId string = keyVault.id
