const like_button_svg = document.getElementById('like-button-svg');

function handleClick() {
    like_button_svg.style.fill = 'red';
};

like_button_svg.addEventListener('click', handleClick)