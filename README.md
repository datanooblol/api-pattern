# Let's the fun begin

Here this repo will serve as a reminder for API project structure and some practices.

When we try to start an api project, what we need to have here are:

- endpoint
- data model for request and response

If you're lucky enough to have someone create a database for you, you're good to go.  
If not, follow my lead.

Start with these fours and the rest is, personally, optional.

## endpoint

Of course, design this first, but you should check how the interaction between users and UI are. Then your design can cover most cases. Make the plan, execute the plan, expect the plan to fail, change the plan...

## schemas

For data contracts that can help you and your team knows what will be in/out your api, so whoever works along side with you or depends on your tasks can start developing some ideas/codes.

## services

For module/function contracts, this can help you decouple you api service logic from database logic, but this should be done after the first twos. Note design wisely, so when you have to update it, you'll not cry at night.

## repositories

If you follow service contracts, you can develop any backend repositories you need i.e. plain-old json, sqlite, postgres, or even no-sql database mongodb, dynamodb. Also the best part is you can test each of it independently from others.

## more later

If you wanna study more, do some research on hexagon architecture with port/adapter
