from django.db import models


class Table(models.Model):
    name = models.CharField(max_length=100)


class Booking(models.Model):
    table = models.ForeignKey(Table, on_delete=models.SET_NULL,  null=True, blank=True,)
    date = models.DateTimeField()
    client_name = models.CharField(max_length=255)
    client_phone = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["table", "date"],
                name="unique_table_booking_time",
            )
        ]
