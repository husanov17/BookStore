document.addEventListener('DOMContentLoaded', () => {
  const grid = document.querySelector('.book-grid');
  const books = document.querySelectorAll('.book-card');
  let currentIndex = 0;

  function showBooks() {
      books.forEach((book, i) => {
          book.style.display = (i >= currentIndex && i < currentIndex + 4) ? 'block' : 'none';
      });
  }

  showBooks();

  // Avtomatik aylantirish (3 soniya)
  setInterval(() => {
      currentIndex += 1;
      if (currentIndex > books.length - 4) currentIndex = 0;
      showBooks();
  }, 3000);
});
