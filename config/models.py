from django.db import models


class Client (models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    balance = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
    
        return self.name
    


class Transaction(models.Model):
    sender = models.ForeignKey(Client, related_name='sent_transactions', on_delete=models.CASCADE)
    reciever = models.ForeignKey(Client, related_name='recieved_transactions', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True)

