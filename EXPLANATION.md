# Explanation Document

## Architectural Decisions & Tradeoffs

1. **Framework Choice**: I used Django and Django REST Framework (DRF) as requested in the assessment. It gave me a solid base to create the `Task` model, secure my endpoints with Simple JWT, and build out the APIs.
2. **Database**: I chose to use SQLite. I decided to stick with it because it was completely sufficient for the assessment requirements and let me focus purely on the backend logic rather than spending time setting up and configuring PostgreSQL on my local machine.
3. **Background Processing**: I used Celery along with Redis as the message broker. Redis is lightweight and handles the task queue perfectly for this setup.
4. **Mocking AI Tools**: Since the instructions specifically said not to use external APIs like OpenAI, I created a local mock system. My Celery worker simply looks at the task type, pauses for a few seconds using `time.sleep()` to simulate processing, and then returns a fake result.

## Problems Faced and Debugging Approaches

- **Learning Celery and Redis**: To be honest, this was my first time using Celery and Redis together, so I really struggled with the initial setup and getting them to communicate properly on my Windows machine. I had to spend a good amount of time figuring out how to run the worker correctly (using `--pool=solo`) so it wouldn't crash.
- **Handling Failures**: I had to figure out how to make a task fail on purpose to test the retry logic. I ended up adding a simple `simulate_error` flag in my JSON data that intentionally throws an error, allowing me to watch Celery retry the task a few times before finally marking it as `FAILED`.

## Alternative Approaches Considered

- **Broker Selection**: I read that RabbitMQ could also be used, but I went with Redis because it seemed a bit more straightforward to get running for a small project like this. 
- **Docker**: I normally would have tried to use Docker to run Redis so I wouldn't have to deal with Windows compatibility issues, but since the assessment strictly said not to use Docker, I just ran things locally.

## Limitations of Current Implementation

- **Mock Data**: The biggest limitation is that the AI processing is completely faked. It doesn't actually process the media or text.
- **Production Readiness**: While SQLite is great for this test, I would definitely need to swap it out for PostgreSQL if this were going to a production environment. 

## AI Usage Disclosure

I used AI tools mainly as a learning resource during this assessment. Since it was my first time working with Celery and Redis, I used AI to help me understand how they work and how to configure them with Django. I also turned to AI whenever I got confused, ran into strange errors, or just needed more clarity on how a specific part of the Django REST Framework was supposed to function.
