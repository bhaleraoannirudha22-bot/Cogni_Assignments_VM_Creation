# Terraform Azure Virtual Machine

This Terraform configuration deploys a secure Linux web server on Azure.

## Usage

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Initialize Terraform:**

    ```bash
    terraform init
    ```

3.  **Create a `terraform.tfvars` file:**

    Create a `terraform.tfvars` file and add the following variables:

    ```terraform
    admin_password = "<your-admin-password>"
    ```

4.  **Apply the configuration:**

    ```bash
    terraform apply
    ```

5.  **Access the web server:**

    The public IP address of the web server will be displayed as an output. You can access the web server by navigating to `http://<public-ip-address>` in your web browser.

6.  **Destroy the infrastructure:**

    ```bash
    terraform destroy
    ```

## Modules

### Network

This module creates a Virtual Network and a Subnet.

#### Input Variables

-   `vnet_name`: Name of the virtual network.
-   `address_space`: Address space for the virtual network.
-   `location`: Azure region where the resources will be created.
-   `resource_group_name`: Name of the resource group.
-   `subnet_name`: Name of the subnet.
-   `subnet_prefix`: Address prefix for the subnet.

#### Outputs

-   `vnet_id`: ID of the virtual network.
-   `subnet_id`: ID of the subnet.

### NSG

This module creates a Network Security Group with rules to allow traffic on ports 22 (SSH) and 80 (HTTP).

#### Input Variables

-   `nsg_name`: Name of the network security group.
-   `location`: Azure region where the resources will be created.
-   `resource_group_name`: Name of the resource group.

#### Outputs

-   `nsg_id`: ID of the network security group.

### VM

This module deploys a Linux Virtual Machine with a web server (NGINX) installed using a custom script extension.

#### Input Variables

-   `vm_name`: Name of the virtual machine.
-   `location`: Azure region where the resources will be created.
-   `resource_group_name`: Name of the resource group.
-   `subnet_id`: ID of the subnet where the VM will be deployed.
-   `nsg_id`: ID of the network security group to associate with the VM's NIC.
-   `vm_size`: Size of the virtual machine.
-   `admin_username`: Admin username for the virtual machine.
-   `admin_password`: Admin password for the virtual machine.

#### Outputs

-   `public_ip_address`: Public IP address of the virtual machine.
