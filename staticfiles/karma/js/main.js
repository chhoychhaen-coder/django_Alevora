$(document).ready(function(){
    "use strict";

    var window_width = $(window).width(),
        window_height = $(window).height(),
        header_height = $(".default-header").height(),
        header_height_static = $(".site-header.static").outerHeight(),
        fitscreen = window_height - header_height;

    $(".fullscreen").css("height", window_height);
    $(".fitscreen").css("height", fitscreen);

    //------- Active Nice Select --------//
    $('select').niceSelect();

    // Dropdown hover functionality
    $('.navbar-nav li.dropdown').hover(function() {
        $(this).find('.dropdown-menu').stop(true, true).delay(200).fadeIn(500);
    }, function() {
        $(this).find('.dropdown-menu').stop(true, true).delay(200).fadeOut(500);
    });

    // Image popup
    $('.img-pop-up').magnificPopup({
        type: 'image',
        gallery:{
            enabled:true
        }
    });

    // Search Toggle
    $("#search_input_box").hide();
    $("#search").on("click", function () {
        $("#search_input_box").slideToggle();
        $("#search_input").focus();
    });
    $("#close_search").on("click", function () {
        $('#search_input_box').slideUp(500);
    });

    /*==========================
        javaScript for sticky header
    ============================*/
    if($(".sticky-header").length) {
        $(".sticky-header").sticky();
    }

    /*=================================
    Javascript for banner area carousel
    ==================================*/
    if($(".active-banner-slider").length) {
        $(".active-banner-slider").owlCarousel({
            items:1,
            autoplay:true, // Changed to true for auto-play
            autoplayTimeout: 5000,
            loop:true,
            nav:true,
            navText:["<i class='fa fa-chevron-left'></i>","<i class='fa fa-chevron-right'></i>"],
            dots:false
        });
    }

    /*=================================
    Javascript for product area carousel
    ==================================*/
    if($(".active-product-area").length) {
        $(".active-product-area").owlCarousel({
            items:1,
            autoplay:true,
            autoplayTimeout: 5000,
            loop:true,
            nav:true,
            navText:["<i class='fa fa-chevron-left'></i>","<i class='fa fa-chevron-right'></i>"],
            dots:false
        });
    }

    /*=================================
    Javascript for single product area carousel
    ==================================*/
    if($(".s_Product_carousel").length) {
        $(".s_Product_carousel").owlCarousel({
            items:1,
            autoplay:true,
            autoplayTimeout: 5000,
            loop:true,
            nav:false,
            dots:true
        });
    }
    
    /*=================================
    Javascript for exclusive area carousel
    ==================================*/
    if($(".active-exclusive-product-slider").length) {
        $(".active-exclusive-product-slider").owlCarousel({
            items:1,
            autoplay:true,
            autoplayTimeout: 5000,
            loop:true,
            nav:true,
            navText:["<i class='fa fa-chevron-left'></i>","<i class='fa fa-chevron-right'></i>"],
            dots:false
        });
    }

    //--------- Accordion Icon Change ---------//
    $('.collapse').on('shown.bs.collapse', function(){
        $(this).parent().find(".lnr-arrow-right").removeClass("lnr-arrow-right").addClass("lnr-arrow-left");
    }).on('hidden.bs.collapse', function(){
        $(this).parent().find(".lnr-arrow-left").removeClass("lnr-arrow-left").addClass("lnr-arrow-right");
    });

    // Smooth scroll for anchor links
    $('.main-menubar a[href*="#"]')
        .not('[href="#"]')
        .not('[href="#0"]')
        .click(function(event) {
            if (location.pathname.replace(/^\//, '') === this.pathname.replace(/^\//, '') && 
                location.hostname === this.hostname) {
                var target = $(this.hash);
                target = target.length ? target : $('[name=' + this.hash.slice(1) + ']');
                if (target.length) {
                    event.preventDefault();
                    $('html, body').animate({
                        scrollTop: target.offset().top - 70
                    }, 1000);
                }
            }
        });

    // Booking form AJAX
    var bookingForm = $('#booking');
    if(bookingForm.length) {
        var submitBtn = $('.submit-btn');
        var alertMsg = $('.alert-msg');

        bookingForm.on('submit', function(e) {
            e.preventDefault();
            
            $.ajax({
                url: 'booking.php',
                type: 'POST',
                dataType: 'html',
                data: bookingForm.serialize(),
                beforeSend: function() {
                    alertMsg.fadeOut();
                    submitBtn.html('Sending....');
                },
                success: function(data) {
                    alertMsg.html(data).fadeIn();
                    bookingForm.trigger('reset');
                    submitBtn.html('Send Message');
                },
                error: function(e) {
                    console.log(e);
                    alertMsg.html('An error occurred. Please try again.').fadeIn();
                    submitBtn.html('Send Message');
                }
            });
        });
    }

    // MailChimp signup
    if($('#mc_embed_signup').length) {
        $('#mc_embed_signup').find('form').ajaxChimp();
    }

    // Countdown timer
    if(document.getElementById("js-countdown")) {
        var countdown = new Date("December 31, 2024"); // Updated to future date

        function getRemainingTime(endtime) {
            var milliseconds = Date.parse(endtime) - Date.parse(new Date());
            var seconds = Math.floor(milliseconds / 1000 % 60);
            var minutes = Math.floor(milliseconds / 1000 / 60 % 60);
            var hours = Math.floor(milliseconds / (1000 * 60 * 60) % 24);
            var days = Math.floor(milliseconds / (1000 * 60 * 60 * 24));

            return {
                'total': milliseconds,
                'seconds': seconds,
                'minutes': minutes,
                'hours': hours,
                'days': days
            };
        }

        function initClock(id, endtime) {
            var counter = document.getElementById(id);
            var daysItem = counter.querySelector('.js-countdown-days');
            var hoursItem = counter.querySelector('.js-countdown-hours');
            var minutesItem = counter.querySelector('.js-countdown-minutes');
            var secondsItem = counter.querySelector('.js-countdown-seconds');

            function updateClock() {
                var time = getRemainingTime(endtime);

                if(daysItem) daysItem.innerHTML = time.days;
                if(hoursItem) hoursItem.innerHTML = ('0' + time.hours).slice(-2);
                if(minutesItem) minutesItem.innerHTML = ('0' + time.minutes).slice(-2);
                if(secondsItem) secondsItem.innerHTML = ('0' + time.seconds).slice(-2);

                if (time.total <= 0) {
                    clearInterval(timeinterval);
                }
            }

            updateClock();
            var timeinterval = setInterval(updateClock, 1000);
        }

        initClock('js-countdown', countdown);
    }

    // Quick view carousel
    if($('.quick-view-carousel-details').length) {
        $('.quick-view-carousel-details').owlCarousel({
            loop: true,
            dots: true,
            items: 1,
        });
    }

    //----- Active No ui slider --------//
    if(document.getElementById("price-range")) {
        var nonLinearSlider = document.getElementById('price-range');
        
        noUiSlider.create(nonLinearSlider, {
            connect: true,
            behaviour: 'tap',
            start: [500, 4000],
            range: {
                'min': [0],
                '10%': [500, 500],
                '50%': [4000, 1000],
                'max': [10000]
            }
        });

        var nodes = [
            document.getElementById('lower-value'),
            document.getElementById('upper-value')
        ];

        nonLinearSlider.noUiSlider.on('update', function (values, handle) {
            if(nodes[handle]) {
                nodes[handle].innerHTML = values[handle];
            }
        });
    }

    //-------- Have Coupon Button Text Toggle Change -------//
    $('.have-btn').on('click', function(e){
        e.preventDefault();
        $('.have-btn span').text(function(i, text){
            return text === "Have a Coupon?" ? "Close Coupon" : "Have a Coupon?";
        });
        $('.cupon-code').fadeToggle("slow");
    });

    // Load more products
    $('.load-more-btn').on('click', function(e){
        e.preventDefault();
        $('.load-product').fadeIn('slow');
        $(this).fadeOut();
    });

    //------- Start Quantity Increase & Decrease Value --------//
    var quantityContainers = document.getElementsByClassName('quantity-container');

    function createBindings(quantityContainer) {
        var quantityAmount = quantityContainer.getElementsByClassName('quantity-amount')[0];
        var increase = quantityContainer.getElementsByClassName('increase')[0];
        var decrease = quantityContainer.getElementsByClassName('decrease')[0];
        
        if(increase) {
            increase.addEventListener('click', function () { 
                increaseValue(quantityAmount); 
            });
        }
        
        if(decrease) {
            decrease.addEventListener('click', function () { 
                decreaseValue(quantityAmount); 
            });
        }
    }

    function initQuantity() {
        for (var i = 0; i < quantityContainers.length; i++) {
            createBindings(quantityContainers[i]);
        }
    }

    function increaseValue(quantityAmount) {
        if(!quantityAmount) return;
        
        var value = parseInt(quantityAmount.value, 10);
        value = isNaN(value) ? 0 : value;
        value++;
        quantityAmount.value = value;
        
        // Trigger change event if needed
        $(quantityAmount).trigger('change');
    }

    function decreaseValue(quantityAmount) {
        if(!quantityAmount) return;
        
        var value = parseInt(quantityAmount.value, 10);
        value = isNaN(value) ? 0 : value;
        if (value > 0) value--;
        quantityAmount.value = value;
        
        // Trigger change event if needed
        $(quantityAmount).trigger('change');
    }

    initQuantity();

    // Google Map initialization
    if ($("#mapBox").length) {
        // Make sure GMaps is loaded
        if(typeof GMaps !== 'undefined') {
            var $lat = $("#mapBox").data("lat");
            var $lon = $("#mapBox").data("lon");
            var $zoom = $("#mapBox").data("zoom") || 12;
            var $marker = $("#mapBox").data("marker");
            var $info = $("#mapBox").data("info");
            var $markerLat = $("#mapBox").data("mlat");
            var $markerLon = $("#mapBox").data("mlon");
            
            var map = new GMaps({
                el: "#mapBox",
                lat: $lat || 40.712776,
                lng: $lon || -74.005974,
                scrollwheel: false,
                scaleControl: true,
                streetViewControl: false,
                panControl: true,
                disableDoubleClickZoom: true,
                mapTypeControl: false,
                zoom: $zoom
            });
            
            // Add marker if coordinates are provided
            if($markerLat && $markerLon) {
                map.addMarker({
                    lat: $markerLat,
                    lng: $markerLon,
                    icon: $marker,
                    infoWindow: {
                        content: $info || 'Location'
                    }
                });
            }
        }
    }

    // Window resize handler
    $(window).on('resize', function() {
        window_width = $(window).width();
        window_height = $(window).height();
        header_height = $(".default-header").height();
        fitscreen = window_height - header_height;
        
        $(".fullscreen").css("height", window_height);
        $(".fitscreen").css("height", fitscreen);
    });
});