jQuery(document).ready(function ($) {

    const ajaxUrl = blogAjax.ajaxurl;

    let currentType = 'all';
    let currentValue = 'all';
    let searchTimer = null;

    /* LOAD POSTS */
    function loadPosts(type = 'all', value = 'all', page = 1) {

        currentType = type;
        currentValue = value;

        $('.filtered-section').show();
        $('.all-section').hide();

        const $container = $('#ajax-post-container');
        $container.html('<p>Loading...</p>');

        $.ajax({
            url: ajaxUrl,
            type: 'POST',
            data: {
                action: 'load_news_posts',
                filter_type: type,
                filter_value: value,
                page: page
            },
            success: function (response) {
                $container.html(response);
                $('html, body').animate({
                    scrollTop: $container.offset().top - 100
                }, 400);
            }
        });
    }

    /* CATEGORY TAB CLICK */
    $('.category-filter').on('click', 'li', function () {

        $('.category-filter li').removeClass('active');
        $(this).addClass('active');

        const type = $(this).data('type') || 'all';
        const value = $(this).data('value') || 'all';

        if (type === 'all') {
            $('.filtered-section').hide();
            $('.all-section').show();
        } else {
            loadPosts(type, value, 1);
        }
    });

    /* PAGINATION CLICK (AJAX) */
    $(document).on('click', '.page-link', function (e) {
        e.preventDefault();

        const page = parseInt($(this).data('page'));
        loadPosts(currentType, currentValue, page);
    });

    /* SEARCH ON KEYUP (DEBOUNCE) */
    $('#blog-search').on('keyup', function () {

        clearTimeout(searchTimer);

        const keyword = $(this).val().trim();

        searchTimer = setTimeout(function () {

            if (keyword.length === 0) {
                $('.filtered-section').hide();
                $('.all-section').show();
                return;
            }

            loadPosts('search', keyword, 1);

        }, 400);
    });


    jQuery(document).on('click', '.section-load-more', function () {

    const $section   = jQuery(this).closest('.blog-section');

    const type       = $section.data('type');      // all_other | taxonomy
    const taxonomy   = $section.data('tax') || ''; // empty for all

    let page         = parseInt($section.attr('data-page')) || 1;
    page++;

    const $button    = jQuery(this);
    const $container = $section.find('.section-posts');
    $button.text('Loading...');

    jQuery.ajax({
        url: blogAjax.ajaxurl,
        type: 'POST',
        data: {
            action: 'load_section_posts',
            type: type,
            taxonomy: taxonomy,
            page: page
        },
        success: function (res) {

            if (!res.trim()) {
                $button.remove();
                return;
            }

            const $response = jQuery('<div>' + res + '</div');
            const isLast    = $response.find('.no-more-posts').length > 0;

            $response.find('.no-more-posts').remove();
            $container.append($response.html());

            $section.attr('data-page', page);

            if (isLast) {
                $button.remove();
            } else {
                $button.text('Load More');
            }
        }
    });
});






});