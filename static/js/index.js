document.addEventListener('DOMContentLoaded', function () {
  // one wide six-panel mosaic per view; arrows, dots, swipe and arrow keys come with bulma-carousel
  bulmaCarousel.attach('.carousel', {
    slidesToScroll: 1,
    slidesToShow: 1,
    loop: true,
    infinite: true,
    autoplay: false,
    pagination: true,
    navigation: true,
    navigationKeys: true,
    breakpoints: [],
  });
});
