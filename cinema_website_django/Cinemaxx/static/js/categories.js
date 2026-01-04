const categoriesContainer = document.querySelector('.categories-container');
const rightArrow = document.querySelectorAll('.arrow-btn')[1];
const leftArrow = document.querySelectorAll('.arrow-btn')[0];
const dots = document.querySelectorAll('.dot');

const categorySets = [
  
  [
    { title: 'Action', images: ['pics/1st photo category.png', 'pics/2nd photo category.png', 'pics/3rd photo category.png', 'pics/4th photo category.png'] },
    { title: 'Adventure', images: ['pics/5th photo category.png', 'pics/6th photo category.png', 'pics/7th photo category.png', 'pics/8th photo category.png'] },
    { title: 'Comedy', images: ['pics/9th photo category.png', 'pics/10th photo category.png', 'pics/11th photo container.png', 'pics/12th photo container.png'] },
    { title: 'Drama', images: ['pics/13th photo category.png', 'pics/14th photo category.png', 'pics/15th photo category.png', 'pics/16th photo.png'] },
    { title: 'Horror', images: ['pics/17th.png', 'pics/18th.png', 'pics/19th.png', 'pics/20th.png'] }
  ],
  
  [
    { title: 'Detective', images: ['pics/21st category.png', 'pics/22nd category.png', 'pics/23rd category.png', 'pics/24th category.png'] },
    { title: 'Romance', images: ['pics/25th category.png', 'pics/26th category.png', 'pics/27th category.png', 'pics/28th category.png'] },
    { title: 'Fantasy', images: ['pics/29th category.png', 'pics/30th category.png', 'pics/31st category.png', 'pics/32nd category.png'] },
    { title: 'Sci-fi', images: ['pics/33rd category.png', 'pics/34th category.png', 'pics/35th category.png', 'pics/36th category.png'] },
    { title: 'Thriller', images: ['pics/37th category.png', 'pics/38th category.png', 'pics/39th category.png', 'pics/40th category.png'] }
  ],
  
  [
    { title: 'Musical', images: ['pics/41.png', 'pics/42.png', 'pics/43.png', 'pics/44.png'] },
    { title: 'Historical', images: ['pics/45.png', 'pics/46.png', 'pics/47.png', 'pics/48.png'] },
    { title: 'War', images: ['pics/49.png', 'pics/50.png', 'pics/51.png', 'pics/52.png'] },
    { title: 'Documentary', images: ['pics/53.png', 'pics/54.png', 'pics/55.png', 'pics/56.png'] },
    { title: 'Crime', images: ['pics/57.png', 'pics/58.png', 'pics/59.png', 'pics/60.png'] }
  ],
  
  [
    { title: 'Cartoons', images: ['pics/61.png', 'pics/62.png', 'pics/63.png', 'pics/64.png'] },
    { title: 'Biographical', images: ['pics/5th photo category.png', 'pics/6th photo category.png', 'pics/7th photo category.png', 'pics/8th photo category.png'] },
    { title: 'Sporty', images: ['pics/69.png', 'pics/70.png', 'pics/71.png', 'pics/72.png'] },
    { title: 'Western', images: ['pics/73.png', 'pics/74.png', 'pics/75.png', 'pics/16th photo.png'] },
    { title: 'Family', images: ['pics/9th photo category.png', 'pics/11th photo container.png', 'pics/30th category.png', 'pics/61.png'] }
  ]
];

let currentSetIndex = 0;

function renderCategories(setIndex) {
  categoriesContainer.innerHTML = '';

  categorySets[setIndex].forEach(category => {
    const card = document.createElement('div');
    card.className = 'category-card';
    card.innerHTML = `
      <div class="card-images">
        ${category.images.map(img => `<img src="${img}" alt="">`).join('')}
      </div>
      <div class="card-footer">
        <h3>${category.title}</h3>
        <span class="arrow">&#8594;</span>
      </div>
      <a class="card-link" href="specific-genre.html?genre=${encodeURIComponent(category.title)}" aria-label="Open ${category.title} genre"></a>
    `;
    categoriesContainer.appendChild(card);
  });

  dots.forEach(dot => dot.classList.remove('active'));
  if (dots[setIndex]) dots[setIndex].classList.add('active');
}

function animateTransition(nextIndex) {
  categoriesContainer.classList.add('fade-out');
  setTimeout(() => {
    renderCategories(nextIndex);
    categoriesContainer.classList.remove('fade-out');
    categoriesContainer.classList.add('fade-in');
    setTimeout(() => categoriesContainer.classList.remove('fade-in'), 300);
  }, 300);
}

rightArrow.addEventListener('click', () => {
  if (currentSetIndex < categorySets.length - 1) {
    currentSetIndex++;
    animateTransition(currentSetIndex);
  }
});

leftArrow.addEventListener('click', () => {
  if (currentSetIndex > 0) {
    currentSetIndex--;
    animateTransition(currentSetIndex);
  }
});

renderCategories(currentSetIndex);