variable "aws_region" {

  description = "AWS Region where resources will be created"

  type = string

}

variable "project_name" {

  description = "Project Name"

  type = string

}

variable "environment" {

  description = "Deployment Environment"

  type = string

}

variable "instance_type" {

  description = "EC2 Instance Type"

  type = string

}

variable "vpc_cidr" {

  description = "VPC CIDR Block"

  type = string

}

variable "public_subnet_cidr" {

  description = "Public Subnet CIDR"

  type = string

}

variable "private_subnet_cidr" {

  description = "Private Subnet CIDR"

  type = string

}