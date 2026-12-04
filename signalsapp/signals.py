import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction
from .  models import Employee

@receiver(post_save,sender=Employee)
def add_employee(sender,instance,created,**kwargs):
        if created:
                print("Receiver Started\nWelcome",instance.name)
                # Q1 Are Djngo signals synchrounous or asynchronous by default --Ans:  synchronous by default
                time.sleep(5)
                print("Receiver Ended")
                #Q2 Do django signals run in same thread as the caller - yes
                print("Receiver Thread Id:  ",threading.current_thread().ident)#
                #Q3 Do Django signals run in the same database transaction as the caller - yes
                print("Inside Transaction",transaction.get_connection().in_atomic_block)
                


#Output--------------------------

#Q1

# >>> from signalsapp.models import Employee
# >>> print("Before saving")
# Before saving
# >>> Employee.objects.create(name='darsana',age=24,email='da@gmail.com',salary=25000,designation='Trainee')
# Receiver Started
# Welcome darsana
# Receiver Ended
# <Employee: darsana>


#  Q2

# >>> import threading
# >>> from signalsapp.models import Employee
# >>> print("caller Thread Id:  ",threading.current_thread().ident)  
# caller Thread Id:   9456
# >>> Employee.objects.create(name='darsana',age=24,email='da@gmail.com',salary=25000,designation='Trainee')
# Receiver Started
# Welcome darsana
# Receiver Thread Id:   9456
# Receiver Ended
# <Employee: darsana>


#Q3
# >>> 
# >>> from django.db import transaction
# >>> from signalsapp.models import Employee
# >>> with transaction.atomic():
# ...     Employee.objects.create(name="Ammu",age=25,email='ammu@gmail.com',salary=50000,designation="Developer")
# ... 
# Receiver Started
# Welcome Ammu
# Inside Transaction True
# Receiver Ended
# <Employee: Ammu>
# >>> 



