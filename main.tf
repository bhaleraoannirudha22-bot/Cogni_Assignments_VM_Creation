provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "rg" {
  name     = var.resource_group_name
  location = var.location
}

module "network" {
  source              = "./modules/network"
  vnet_name           = "my-vnet"
  address_space       = ["10.0.0.0/16"]
  subnet_name         = "my-subnet"
  subnet_prefix       = ["10.0.1.0/24"]
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
}

module "nsg" {
  source              = "./modules/nsg"
  nsg_name            = "my-nsg"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
}

module "vm" {
  source              = "./modules/vm"
  vm_name             = "my-vm"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  subnet_id           = module.network.subnet_id
  nsg_id              = module.nsg.nsg_id
  admin_username      = var.admin_username
  admin_password      = var.admin_password
}
