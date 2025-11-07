output "public_ip_address" {
  description = "Public IP address of the virtual machine"
  value       = module.vm.public_ip_address
}
