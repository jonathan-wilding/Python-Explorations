celery = input("What vegetable are you cooking with? ")
if celery.lower() == "celery":
    celery_boxes = int(input("How many boxes of celery? "))
    celery_weight = int(input("How much weight per box? "))
    celery_partials = float(input("What is the weight of any partials? "))
    print()
    total_weight = (celery_boxes * celery_weight) + celery_partials
    print("Total weight : {} lbs".format(total_weight))
elif celery.lower() == "carrots":
    carrots_boxes = int(input("How many boxes of carrots? "))
    carrots_weight = int(input("How much do the boxes of carrots weigh?"))
    carrots_partials = float(input("How much does the partial weigh? "))
    print()
    total_weight = (carrots_boxes * carrots_weight) + carrots_partials
    print("Total weight: {} lbs".format(total_weight))
else:
    print()
    print("This is the vegetable you are cooking with: {}".format(celery))