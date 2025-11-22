CREATE TABLE goodreads (
            book_id INTEGER PRIMARY KEY,
            title TEXT,
            author TEXT,
            isbn TEXT,
            isbn13 TEXT,
            my_rating INTEGER,
            date_read TEXT,
            my_review TEXT,
            original_publication_year INTEGER
        );
CREATE TABLE goodreads_meta (id INTEGER PRIMARY KEY AUTOINCREMENT, book_id INTEGER, bookshop_slug TEXT, no_bookshop BOOLEAN, FOREIGN KEY(book_id) REFERENCES goodreads(book_id));
CREATE TABLE sqlite_sequence(name,seq);
CREATE UNIQUE INDEX idx_goodreads_meta_book_id ON goodreads_meta (book_id);
CREATE TABLE goodreads_reread (
	id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
	book_id INTEGER NOT NULL,
	date_read TEXT(10) NOT NULL
);
