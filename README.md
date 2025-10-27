# Dolibarr

## Installation

```
docker compose up -d
[+] Running 6/6
 ✔ Network dolibarr_default            Created                                                                     0.0s 
 ✔ Volume dolibarr_dolibarr_mariadb    Created                                                                     0.0s 
 ✔ Volume dolibarr_dolibarr_documents  Created                                                                     0.0s 
 ✔ Volume dolibarr_dolibarr_custom     Created                                                                     0.0s 
 ✔ Container dolibarr-mariadb-1        Started                                                                     0.2s 
 ✔ Container dolibarr-web-1            Started                                                                     0.2s
```

## Setup

![Login Page](./Assets/Login%20Page.png)

Head to URL [http://localhost/](http://localhost/).
You are the `SuperAdmin`, you can log as user: `admin` password: `admin`.

## Change SuperAdmin Password

![User & Group > Users > List of users](./Assets/User%20&%20Group%20>%20Users%20>%20List%20of%20users.png)
User & Group > Users > List of users

![User & Group > Users > List of users > SuperAdmin modify](./Assets/User%20&%20Group%20>%20Users%20>%20List%20of%20users%20>%20SuperAdmin%20modify.png)
User & Group > Users > List of users > SuperAdmin modify.

![User & Group > Users > List of users > SuperAdmin password](./Assets/User%20&%20Group%20>%20Users%20>%20List%20of%20users%20>%20SuperAdmin%20password.png)
User & Group > Users > List of users > SuperAdmin password change to `admin0123456`.

## Activate REST API module

![Setup > Modules & Applications > API module setup activate](./Assets/Setup%20>%20Modules%20&%20Applications%20>%20API%20module%20setup%20activate.png)

## Create DolAPI User

![User & Group > Users > New user dolapiuser](./Assets/User%20&%20Group%20>%20Users%20>%20New%20user%20dolapiuser.png)

Login: `dolapiuser`
Passwd: `dolapiuser0123456`
Key for API: `6CcRDaBfz14cyJR9U6r3T79C4kKOdov2`

## Create DolAPI Group & Permissions

![User & Group > Groups > new Group > DolAPIGroup](./Assets/User%20&%20Group%20>%20Groups%20>%20new%20Group%20>%20DolAPIGroup.png)


![User & Group > Groups > new Group > DolAPIGroup add user](./Assets/User%20&%20Group%20>%20Groups%20>%20new%20Group%20>%20DolAPIGroup%20add%20user.png)


![User & Group > Groups > new Group > DolAPIGroup permissions](./Assets/User%20&%20Group%20>%20Groups%20>%20new%20Group%20>%20DolAPIGroup%20permissions.png)

![User & Group > Users > List of users - dolapiuser permissions](./Assets/User%20&%20Group%20>%20Users%20>%20List%20of%20users%20>%20dolapiuser%20permissions.png)


## REST API Documentation

![Swagger](./Assets/Swagger%20REST%20API%20documentation.png)

