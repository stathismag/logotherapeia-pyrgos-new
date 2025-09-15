# Create the comprehensive JavaScript file
js_content = '''// Mobile Menu Toggle
const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('nav-menu');

if (hamburger && navMenu) {
    hamburger.addEventListener('click', () => {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });

    // Close mobile menu when clicking on a link
    document.querySelectorAll('.nav-link').forEach(n => n.addEventListener('click', () => {
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
    }));
}

// Smooth Scrolling for Navigation Links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            const headerOffset = 100;
            const elementPosition = target.getBoundingClientRect().top;
            const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

            window.scrollTo({
                top: offsetPosition,
                behavior: 'smooth'
            });
        }
    });
});

// Active Navigation Link Highlighting
window.addEventListener('scroll', () => {
    let current = '';
    const sections = document.querySelectorAll('section');
    
    sections.forEach(section => {
        const sectionTop = section.getBoundingClientRect().top;
        const sectionHeight = section.clientHeight;
        if (sectionTop <= 150 && sectionTop + sectionHeight > 150) {
            current = section.getAttribute('id');
        }
    });

    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
});

// Header Background on Scroll
window.addEventListener('scroll', () => {
    const header = document.querySelector('.header');
    if (window.scrollY > 100) {
        header.style.background = 'rgba(255, 255, 255, 0.95)';
        header.style.backdropFilter = 'blur(10px)';
    } else {
        header.style.background = 'white';
        header.style.backdropFilter = 'none';
    }
});

// Contact Form Handler
const contactForm = document.getElementById('contactForm');
if (contactForm) {
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Get form data
        const formData = new FormData(this);
        const name = formData.get('name');
        const email = formData.get('email');
        const phone = formData.get('phone');
        const message = formData.get('message');
        
        // Basic validation
        if (!name || !email || !message) {
            showNotification('Παρακαλώ συμπληρώστε όλα τα υποχρεωτικά πεδία', 'error');
            return;
        }
        
        if (!isValidEmail(email)) {
            showNotification('Παρακαλώ εισάγετε έγκυρη διεύθυνση email', 'error');
            return;
        }
        
        // Simulate form submission
        const submitBtn = this.querySelector('button[type="submit"]');
        const originalText = submitBtn.textContent;
        
        submitBtn.textContent = 'Αποστολή...';
        submitBtn.disabled = true;
        
        // Simulate server delay
        setTimeout(() => {
            showNotification('Το μήνυμά σας στάλθηκε επιτυχώς!', 'success');
            this.reset();
            submitBtn.textContent = originalText;
            submitBtn.disabled = false;
        }, 1500);
    });
}

// Email validation function
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Notification system
function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotifications = document.querySelectorAll('.notification');
    existingNotifications.forEach(notification => notification.remove());
    
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : '#17a2b8'};
        color: white;
        padding: 15px 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        z-index: 10000;
        max-width: 300px;
        font-weight: 500;
        opacity: 0;
        transform: translateX(100%);
        transition: all 0.3s ease;
    `;
    
    notification.textContent = message;
    
    // Add to document
    document.body.appendChild(notification);
    
    // Animate in
    requestAnimationFrame(() => {
        notification.style.opacity = '1';
        notification.style.transform = 'translateX(0)';
    });
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        notification.style.opacity = '0';
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

// Accessibility Features
let currentFontSize = 16;

// Font size controls
const increaseFontBtn = document.getElementById('increase-font');
const decreaseFontBtn = document.getElementById('decrease-font');

if (increaseFontBtn) {
    increaseFontBtn.addEventListener('click', () => {
        if (currentFontSize < 24) {
            currentFontSize += 2;
            document.body.style.fontSize = currentFontSize + 'px';
            localStorage.setItem('fontSize', currentFontSize);
        }
    });
}

if (decreaseFontBtn) {
    decreaseFontBtn.addEventListener('click', () => {
        if (currentFontSize > 12) {
            currentFontSize -= 2;
            document.body.style.fontSize = currentFontSize + 'px';
            localStorage.setItem('fontSize', currentFontSize);
        }
    });
}

// Load saved font size
window.addEventListener('load', () => {
    const savedFontSize = localStorage.getItem('fontSize');
    if (savedFontSize) {
        currentFontSize = parseInt(savedFontSize);
        document.body.style.fontSize = currentFontSize + 'px';
    }
});

// Text-to-Speech functionality
const textToSpeechBtn = document.getElementById('text-to-speech');
let isReading = false;

if (textToSpeechBtn) {
    textToSpeechBtn.addEventListener('click', () => {
        if (!isReading) {
            startTextToSpeech();
        } else {
            stopTextToSpeech();
        }
    });
}

function startTextToSpeech() {
    if ('responsiveVoice' in window) {
        // Get visible text content
        const textElements = document.querySelectorAll('h1, h2, h3, p');
        let textContent = '';
        
        textElements.forEach(element => {
            if (isElementInViewport(element)) {
                textContent += element.textContent + '. ';
            }
        });
        
        if (textContent.trim()) {
            responsiveVoice.speak(textContent, "Greek Female", {
                onstart: function() {
                    isReading = true;
                    textToSpeechBtn.innerHTML = '<i class="fas fa-stop"></i>';
                    textToSpeechBtn.title = 'Διακοπή ανάγνωσης';
                },
                onend: function() {
                    isReading = false;
                    textToSpeechBtn.innerHTML = '<i class="fas fa-volume-up"></i>';
                    textToSpeechBtn.title = 'Ανάγνωση κειμένου';
                }
            });
        }
    } else if ('speechSynthesis' in window) {
        // Fallback to Web Speech API
        const textElements = document.querySelectorAll('h1, h2, h3, p');
        let textContent = '';
        
        textElements.forEach(element => {
            if (isElementInViewport(element)) {
                textContent += element.textContent + '. ';
            }
        });
        
        if (textContent.trim()) {
            const utterance = new SpeechSynthesisUtterance(textContent);
            utterance.lang = 'el-GR';
            utterance.rate = 0.8;
            
            utterance.onstart = function() {
                isReading = true;
                textToSpeechBtn.innerHTML = '<i class="fas fa-stop"></i>';
                textToSpeechBtn.title = 'Διακοπή ανάγνωσης';
            };
            
            utterance.onend = function() {
                isReading = false;
                textToSpeechBtn.innerHTML = '<i class="fas fa-volume-up"></i>';
                textToSpeechBtn.title = 'Ανάγνωση κειμένου';
            };
            
            speechSynthesis.speak(utterance);
        }
    } else {
        showNotification('Η λειτουργία ανάγνωσης κειμένου δεν υποστηρίζεται σε αυτό το πρόγραμμα περιήγησης', 'error');
    }
}

function stopTextToSpeech() {
    if ('responsiveVoice' in window) {
        responsiveVoice.cancel();
    } else if ('speechSynthesis' in window) {
        speechSynthesis.cancel();
    }
    
    isReading = false;
    textToSpeechBtn.innerHTML = '<i class="fas fa-volume-up"></i>';
    textToSpeechBtn.title = 'Ανάγνωση κειμένου';
}

// Helper function to check if element is in viewport
function isElementInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Scroll animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe elements for scroll animations
document.addEventListener('DOMContentLoaded', () => {
    const animateElements = document.querySelectorAll('.service-card, .article-card, .contact-item');
    
    animateElements.forEach((element, index) => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(30px)';
        element.style.transition = `all 0.6s ease ${index * 0.1}s`;
        observer.observe(element);
    });
});

// Loading screen
window.addEventListener('load', () => {
    const loadingScreen = document.getElementById('loading-screen');
    if (loadingScreen) {
        loadingScreen.style.opacity = '0';
        setTimeout(() => {
            loadingScreen.style.display = 'none';
        }, 500);
    }
});

// Keyboard navigation
document.addEventListener('keydown', (e) => {
    // Alt + M for mobile menu toggle
    if (e.altKey && e.key === 'm') {
        e.preventDefault();
        if (hamburger) {
            hamburger.click();
        }
    }
    
    // Alt + C for contact form focus
    if (e.altKey && e.key === 'c') {
        e.preventDefault();
        const contactForm = document.getElementById('contactForm');
        if (contactForm) {
            contactForm.scrollIntoView({ behavior: 'smooth' });
            const firstInput = contactForm.querySelector('input[type="text"]');
            if (firstInput) {
                firstInput.focus();
            }
        }
    }
    
    // Escape key to close mobile menu
    if (e.key === 'Escape' && navMenu && navMenu.classList.contains('active')) {
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
    }
});

// Performance monitoring
if ('performance' in window) {
    window.addEventListener('load', () => {
        const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
        console.log('Page load time:', loadTime + 'ms');
        
        // Report slow loading times (optional analytics integration point)
        if (loadTime > 3000) {
            console.warn('Slow page load detected:', loadTime + 'ms');
        }
    });
}

// Service Worker registration (for PWA capabilities)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    });
}

// Cookie consent (basic implementation)
function showCookieConsent() {
    if (!localStorage.getItem('cookieConsent')) {
        const cookieBanner = document.createElement('div');
        cookieBanner.style.cssText = `
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: #333;
            color: white;
            padding: 20px;
            z-index: 10001;
            text-align: center;
            font-size: 14px;
        `;
        
        cookieBanner.innerHTML = `
            <p>Αυτός ο ιστότοπος χρησιμοποιεί cookies για την βελτίωση της εμπειρίας σας.</p>
            <button onclick="acceptCookies()" style="
                background: var(--primary-color);
                color: white;
                border: none;
                padding: 8px 16px;
                margin-left: 10px;
                border-radius: 4px;
                cursor: pointer;
            ">Αποδοχή</button>
        `;
        
        document.body.appendChild(cookieBanner);
    }
}

function acceptCookies() {
    localStorage.setItem('cookieConsent', 'true');
    const cookieBanner = document.querySelector('[style*="position: fixed"][style*="bottom: 0"]');
    if (cookieBanner) {
        cookieBanner.remove();
    }
}

// Initialize cookie consent on load
document.addEventListener('DOMContentLoaded', () => {
    setTimeout(showCookieConsent, 2000);
});

// Google Maps integration placeholder
function initMap() {
    // This would integrate with Google Maps API
    const mapContainer = document.querySelector('.map-placeholder');
    if (mapContainer && window.google && google.maps) {
        const map = new google.maps.Map(mapContainer, {
            center: { lat: 39.6243, lng: 19.9217 }, // Corfu coordinates
            zoom: 15
        });
        
        const marker = new google.maps.Marker({
            position: { lat: 39.6243, lng: 19.9217 },
            map: map,
            title: 'Εξέλιξις - Κέντρο Λογοθεραπείας'
        });
    }
}

// Social media sharing
function shareOnSocial(platform, url = window.location.href, text = document.title) {
    const shareUrls = {
        facebook: `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`,
        twitter: `https://twitter.com/intent/tweet?url=${encodeURIComponent(url)}&text=${encodeURIComponent(text)}`,
        linkedin: `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`,
        whatsapp: `https://wa.me/?text=${encodeURIComponent(text + ' ' + url)}`
    };
    
    if (shareUrls[platform]) {
        window.open(shareUrls[platform], '_blank', 'width=600,height=400');
    }
}

// Print functionality
function printPage() {
    window.print();
}

// Add print button functionality
document.addEventListener('DOMContentLoaded', () => {
    const printBtns = document.querySelectorAll('[data-print]');
    printBtns.forEach(btn => {
        btn.addEventListener('click', printPage);
    });
});'''

# Write the JavaScript file
with open("logotherapeia-website/assets/js/script.js", "w", encoding="utf-8") as f:
    f.write(js_content)

print("Created script.js successfully!")