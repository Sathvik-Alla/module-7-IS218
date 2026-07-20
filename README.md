# QR Code Generator

This project is a command-line QR Code Generator written in Python. It accepts a website URL, validates the URL, creates a QR code image, and saves the generated image in the `qr_codes` directory.

The application is containerized with Docker and runs as a non-root user for improved security.

## Features

- Generates QR codes from HTTP and HTTPS URLs
- Validates user input
- Saves QR codes as PNG images
- Creates application logs
- Supports configurable QR code colors
- Includes automated tests with pytest
- Includes a GitHub Actions CI workflow
- Uses a secure non-root Docker user

## Project Structure

```text
.
├── .github
│   └── workflows
│       └── tests.yml
├── tests
│   └── test_main.py
├── .dockerignore
├── Dockerfile
├── main.py
├── README.md
└── requirements.txt