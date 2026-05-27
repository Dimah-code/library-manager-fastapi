# Library Manager

A Library Manager that helps you manage your books, share, upload books with your friends.

## Table of Contents

- [About the Project](#about-the-project)
  - [Built With](#built-with)
    - [Tech Stack](#tech-stack)
    - [Key Features](#key-features)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Setup and Install](#setup-and-install)
  - [Usage](#usage)
- [Contributing](#contributing)
- [Show Your Support](#show-your-support)
- [License](#license)

## About the Project <a id="about-the-project"></a>

This repository contains a FastAPI project for share and manage your books. You can build applications or website interfaces using this API. The project allows you to easily organize, sort, upload, share your books, with JWT authentication support.

### Built With <a id="built-with"></a>

#### Tech Stack <a id="tech-stack"></a>

- **Language**: Python
- **Framework**: FastAPI
- **Database**: PostgreSQL

#### Key Features <a id="key-features"></a>

- Create, read, update, and delete books
- JWT authentication
- Admin endpoints

## Getting Started <a id="getting-started"></a>

Follow these steps to run the project locally.

### Prerequisites <a id="prerequisites"></a>

```sh
git
python
docker
postgresql
```

### Setup and Install <a id="setup-and-install"></a>

Clone the repository to your desired folder:

```sh
# Clone the repository
git clone https://github.com/geekmanesh/library-manager-fastapi.git
cd library-manager-fastapi

# Build the Docker image
make build

# Run the Docker container
make up
```

### Usage <a id="usage"></a>

Once the application is running, open your browser and go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to see the interactive API documentation for all endpoints.

## Contributing <a id="contributing"></a>

Contributions are welcome. See [CONTRIBUTING.md](/docs/CONTRIBUTING.md) for more information.

## Show Your Support <a id="show-your-support"></a>

If you find this project useful, please consider supporting it.

## License <a id="license"></a>

This project is licensed under the MIT License. See the [LICENSE](/LICENSE) file for details.