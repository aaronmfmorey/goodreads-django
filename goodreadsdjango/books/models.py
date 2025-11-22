from django.db import models


class Goodreads(models.Model):
    """Model representing a book from Goodreads export."""
    book_id = models.IntegerField(primary_key=True)
    title = models.TextField(blank=True, null=True)
    author = models.TextField(blank=True, null=True)
    isbn = models.TextField(blank=True, null=True)
    isbn13 = models.TextField(blank=True, null=True)
    my_rating = models.IntegerField(blank=True, null=True)
    date_read = models.TextField(blank=True, null=True)
    my_review = models.TextField(blank=True, null=True)
    original_publication_year = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False  # Use existing database table
        db_table = 'goodreads'

    def __str__(self):
        return f"{self.title} by {self.author}" if self.title else f"Book {self.book_id}"


class GoodreadsMeta(models.Model):
    """Model representing metadata for Goodreads books."""
    id = models.AutoField(primary_key=True)
    book_id = models.OneToOneField(
        Goodreads,
        on_delete=models.CASCADE,
        db_column='book_id',
        related_name='meta'
    )
    bookshop_slug = models.TextField(blank=True, null=True)
    no_bookshop = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False  # Use existing database table
        db_table = 'goodreads_meta'

    def __str__(self):
        return f"Meta for {self.book_id.title}" if self.book_id.title else f"Meta for book {self.book_id.book_id}"


class GoodreadsReread(models.Model):
    """Model representing re-read dates for books."""
    id = models.AutoField(primary_key=True)
    book_id = models.ForeignKey(
        Goodreads,
        on_delete=models.CASCADE,
        db_column='book_id',
        related_name='rereads'
    )
    date_read = models.CharField(max_length=10)

    class Meta:
        managed = False  # Use existing database table
        db_table = 'goodreads_reread'

    def __str__(self):
        return f"Reread of {self.book_id.title} on {self.date_read}" if self.book_id.title else f"Reread of book {self.book_id.book_id} on {self.date_read}"
