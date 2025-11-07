#!/bin/bash

# Update package manager and install NGINX
apt-get update
apt-get install -y nginx

# Start NGINX service
systemctl start nginx
systemctl enable nginx
