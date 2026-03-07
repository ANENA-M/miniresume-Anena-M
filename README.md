                 Mini Resume Management API
    This project is developeed using Django and django framework.

                        Features
    . Create candidate profile with resume upload
    .View all candidate
    .filter cnadidates by skill,experience,graduation year,
    .get candidate by ID
    .Delete candidate

               Installation setup
    1- install requirements
       pp install-r requirements.txt
    2- run migrations
       python manage.py makemigrations
       python manage.py migrate
    3-run server
       pyton manage.py runserver

               API Endpoint
    create candidate
        POST/api/candidates/create
    List candidate
       GET/api/ccandidates//
    delete candidate
       DELETE/api/candidates/delete//
