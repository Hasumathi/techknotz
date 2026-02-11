
responses={
    "hi": "Hello! welcome to hasu's cafe. How can I Help you ?",
    "reservation details": "Reservation has to be made minimum 12 hours before.",
    "reserve a table": "Choose the time slot for us to book a table-Afternoon 12-2, 2-4, Evening 6-8,8-10 .",
    "menu": "Our cafe offers a variety of menu starting from Indian, Chinese, Italian, French cuisines.",
    "cost": "Per person it costs about 400-500 approx for a complete meal .",
    "location": "Near tamabaram railway station.",
    "contact": "Hasumathi-7358180948.",
    "offers": "upto 10% offer on weekdays and orders above 1000.",
    "time": "noon 12-night 10.30pm.",
    "total person":  "the cafe an accomodate upto 30 people at a time.",
    "party": "yes party orders undertaken.",
    "leave":"works all days",
    "review":"4.5 star rating",
    "signature dishes":"pasta"
    
}

while True:
    msg = input("You: ").lower()

    found = 0
    for key in responses:
        if key in msg:
            print("Bot:", responses[key])
            found += 1
            

    if not found:
        print("Bot: Sorry, I didnt't understand")