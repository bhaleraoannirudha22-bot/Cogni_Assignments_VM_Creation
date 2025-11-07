output "public_ip_address" {
  description = "Public IP address of the virtual machine"
  value       = azurerm_public_ip.pip.ip_address
}
