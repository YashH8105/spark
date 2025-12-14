// Cart functionality
function updateCartCount() {
    fetch('/cart')
        .then(response => response.text())
        .then(html => {
            const parser = new DOMParser();
            const doc = parser.parseFromString(html, 'text/html');
            const cartItems = doc.querySelectorAll('.cart-item');
            const cartCount = cartItems.length;
            document.getElementById('cart-count').textContent = cartCount;
        })
        .catch(error => console.error('Error updating cart count:', error));
}

function addToCart(productId, quantity = 1) {
    fetch('/api/cart/add', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            product_id: productId,
            quantity: quantity
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Product added to cart!', 'success');
            updateCartCount();
        } else {
            showNotification('Failed to add product to cart', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('An error occurred', 'error');
    });
}

function removeFromCart(productId) {
    if (confirm('Are you sure you want to remove this item from your cart?')) {
        fetch('/api/cart/remove', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                product_id: productId
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showNotification('Product removed from cart', 'success');
                location.reload();
            }
        })
        .catch(error => console.error('Error:', error));
    }
}

// Notification system
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        padding: 1rem 1.5rem;
        background-color: ${type === 'success' ? '#10b981' : '#ef4444'};
        color: white;
        border-radius: 0.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Product filtering
function filterProducts(category) {
    const products = document.querySelectorAll('.product-card');
    const filterBtns = document.querySelectorAll('.filter-btn');
    
    // Update active button
    filterBtns.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    // Filter products
    products.forEach(product => {
        if (category === 'all' || product.dataset.category === category) {
            product.style.display = 'block';
            product.style.animation = 'fadeIn 0.5s ease-out';
        } else {
            product.style.display = 'none';
        }
    });
}

// Chatbot functionality
function toggleChatbot() {
    const chatbot = document.getElementById('chatbot');
    chatbot.classList.toggle('active');
    
    // Focus input when opening
    if (chatbot.classList.contains('active')) {
        document.getElementById('chatbot-input').focus();
    }
}

function sendMessage() {
    const input = document.getElementById('chatbot-input');
    const message = input.value.trim();
    
    if (message === '') return;
    
    // Display user message
    displayMessage(message, 'user');
    
    // Clear input
    input.value = '';
    
    // Show typing indicator
    displayTypingIndicator();
    
    // Send to backend
    fetch('/api/chatbot', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
        // Remove typing indicator
        removeTypingIndicator();
        
        // Display bot response
        setTimeout(() => {
            displayMessage(data.response, 'bot');
        }, 500);
    })
    .catch(error => {
        console.error('Error:', error);
        removeTypingIndicator();
        displayMessage('Sorry, I encountered an error. Please try again.', 'bot');
    });
}

function displayMessage(message, sender) {
    const messagesContainer = document.getElementById('chatbot-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `${sender}-message`;
    
    // Add Virat styling for bot messages
    if (sender === 'bot') {
        messageDiv.classList.add('virat-message');
    }
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Add Virat's motivational phrases randomly
    if (sender === 'bot') {
        const viratPhrases = [
            '💪 ', '🏏 ', '👑 ', '🔥 ', '💯 '
        ];
        const randomEmoji = viratPhrases[Math.floor(Math.random() * viratPhrases.length)];
        contentDiv.innerHTML = randomEmoji + message;
    } else {
        contentDiv.textContent = message;
    }
    
    messageDiv.appendChild(contentDiv);
    messagesContainer.appendChild(messageDiv);
    
    // Scroll to bottom
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function displayTypingIndicator() {
    const messagesContainer = document.getElementById('chatbot-messages');
    const typingDiv = document.createElement('div');
    typingDiv.className = 'bot-message typing-indicator';
    typingDiv.id = 'typing-indicator';
    typingDiv.innerHTML = `
        <div class="message-content">
            <span class="dot"></span>
            <span class="dot"></span>
            <span class="dot"></span>
        </div>
    `;
    
    // Add typing animation styles
    const typingStyle = document.createElement('style');
    typingStyle.id = 'typing-style';
    typingStyle.textContent = `
        .typing-indicator .message-content {
            display: flex;
            gap: 5px;
            padding: 1rem;
        }
        .typing-indicator .dot {
            width: 8px;
            height: 8px;
            background-color: #9ca3af;
            border-radius: 50%;
            animation: typing 1.4s infinite;
        }
        .typing-indicator .dot:nth-child(2) {
            animation-delay: 0.2s;
        }
        .typing-indicator .dot:nth-child(3) {
            animation-delay: 0.4s;
        }
        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
                opacity: 0.5;
            }
            30% {
                transform: translateY(-10px);
                opacity: 1;
            }
        }
    `;
    
    if (!document.getElementById('typing-style')) {
        document.head.appendChild(typingStyle);
    }
    
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function removeTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) {
        indicator.remove();
    }
}

function handleChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

// Mobile menu toggle
function toggleMobileMenu() {
    const navLinks = document.querySelector('.nav-links');
    navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
}

// Smooth scrolling for anchor links
document.addEventListener('DOMContentLoaded', function() {
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            // Skip if it's just '#'
            if (href === '#') {
                e.preventDefault();
                return;
            }
            
            const target = document.querySelector(href);
            
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Update cart count on page load
    updateCartCount();
});

// Search functionality (if needed in future)
function searchProducts(query) {
    const products = document.querySelectorAll('.product-card');
    const searchQuery = query.toLowerCase();
    
    products.forEach(product => {
        const productName = product.querySelector('h3').textContent.toLowerCase();
        const productDesc = product.querySelector('.product-description').textContent.toLowerCase();
        
        if (productName.includes(searchQuery) || productDesc.includes(searchQuery)) {
            product.style.display = 'block';
        } else {
            product.style.display = 'none';
        }
    });
}

// Add to cart animation
function animateCartIcon() {
    const cartIcon = document.querySelector('.cart-link');
    cartIcon.style.animation = 'bounce 0.5s ease';
    
    setTimeout(() => {
        cartIcon.style.animation = '';
    }, 500);
}

// Add bounce animation CSS
const bounceStyle = document.createElement('style');
bounceStyle.textContent = `
    @keyframes bounce {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-10px);
        }
    }
`;
document.head.appendChild(bounceStyle);

// Dexter's Lab Widget Functions
function toggleDexterLab() {
    const lab = document.getElementById('dexter-lab');
    lab.classList.toggle('active');
}

function analyzeProducts() {
    const resultsDiv = document.getElementById('lab-results');
    resultsDiv.innerHTML = '<div class="lab-loading"><i class="fas fa-atom fa-3x"></i><p>Analyzing products...</p></div>';
    
    setTimeout(() => {
        // Check if we're on admin dashboard (has table) or customer page (has cards)
        const isAdminPage = document.querySelector('.admin-section') !== null;
        let totalProducts = 0;
        const categories = new Set();
        let totalPrice = 0;
        
        if (isAdminPage) {
            // Admin dashboard - parse from table
            const rows = document.querySelectorAll('.products-table tbody tr');
            totalProducts = rows.length;
            
            rows.forEach(row => {
                const cells = row.querySelectorAll('td');
                if (cells.length >= 4) {
                    const category = cells[2]?.textContent.trim();
                    if (category && category !== 'N/A') categories.add(category);
                    
                    const priceText = cells[3]?.textContent;
                    if (priceText) {
                        const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
                        if (!isNaN(price)) totalPrice += price;
                    }
                }
            });
        } else {
            // Customer page - parse from product cards
            const products = document.querySelectorAll('.product-card');
            totalProducts = products.length;
            
            products.forEach(product => {
                const category = product.dataset.category;
                if (category) categories.add(category);
                
                const priceText = product.querySelector('.product-price')?.textContent;
                if (priceText) {
                    const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
                    if (!isNaN(price)) totalPrice += price;
                }
            });
        }
        
        const avgPrice = totalProducts > 0 ? (totalPrice / totalProducts).toFixed(2) : 0;
        
        resultsDiv.innerHTML = `
            <div class="lab-result-item">
                <strong>🔬 Analysis Complete!</strong>
            </div>
            <div class="lab-result-item">
                <strong>Total Products:</strong> ${totalProducts} items
            </div>
            <div class="lab-result-item">
                <strong>Categories:</strong> ${categories.size} types
            </div>
            <div class="lab-result-item">
                <strong>Average Price:</strong> ₹${avgPrice}
            </div>
            <div class="lab-result-item">
                <strong>Lab Verdict:</strong> ${totalProducts > 5 ? 'Great variety! 🎉' : 'Growing inventory 📈'}
            </div>
        `;
    }, 2000);
}

function generateRecommendation() {
    const resultsDiv = document.getElementById('lab-results');
    resultsDiv.innerHTML = '<div class="lab-loading"><i class="fas fa-brain fa-3x"></i><p>Running AI algorithms...</p></div>';
    
    setTimeout(() => {
        const recommendations = [
            {
                icon: '💻',
                title: 'Tech Enthusiast',
                desc: 'Check out our electronics section for latest gadgets!'
            },
            {
                icon: '🎧',
                title: 'Audio Lover',
                desc: 'Premium headphones with amazing sound quality available!'
            },
            {
                icon: '⌚',
                title: 'Fitness Tracker',
                desc: 'Smart watches to monitor your health goals!'
            },
            {
                icon: '📱',
                title: 'Mobile User',
                desc: 'Latest smartphones with cutting-edge features!'
            }
        ];
        
        const random = recommendations[Math.floor(Math.random() * recommendations.length)];
        
        resultsDiv.innerHTML = `
            <div class="lab-result-item">
                <strong>🧠 Smart Recommendation</strong>
            </div>
            <div class="lab-result-item">
                ${random.icon} <strong>${random.title}</strong><br>
                ${random.desc}
            </div>
            <div class="lab-result-item">
                <strong>Lab Confidence:</strong> ${Math.floor(Math.random() * 20 + 80)}% 
            </div>
            <div class="lab-result-item">
                <strong>Dexter says:</strong> "Trust the science!" 🔬
            </div>
        `;
    }, 2500);
}

function priceComparison() {
    const resultsDiv = document.getElementById('lab-results');
    resultsDiv.innerHTML = '<div class="lab-loading"><i class="fas fa-calculator fa-3x"></i><p>Calculating best deals...</p></div>';
    
    setTimeout(() => {
        const isAdminPage = document.querySelector('.admin-section') !== null;
        let minPrice = Infinity;
        let maxPrice = 0;
        let minProduct = 'N/A';
        let maxProduct = 'N/A';
        
        if (isAdminPage) {
            // Admin dashboard - parse from table
            const rows = document.querySelectorAll('.products-table tbody tr');
            
            rows.forEach(row => {
                const cells = row.querySelectorAll('td');
                if (cells.length >= 4) {
                    const productName = cells[1]?.textContent.trim() || 'Unknown';
                    const priceText = cells[3]?.textContent;
                    
                    if (priceText) {
                        const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
                        if (!isNaN(price)) {
                            if (price < minPrice) {
                                minPrice = price;
                                minProduct = productName;
                            }
                            if (price > maxPrice) {
                                maxPrice = price;
                                maxProduct = productName;
                            }
                        }
                    }
                }
            });
        } else {
            // Customer page - parse from product cards
            const products = document.querySelectorAll('.product-card');
            
            products.forEach(product => {
                const priceText = product.querySelector('.product-price')?.textContent;
                const productName = product.querySelector('h3')?.textContent || 'Unknown';
                
                if (priceText) {
                    const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
                    if (!isNaN(price)) {
                        if (price < minPrice) {
                            minPrice = price;
                            minProduct = productName;
                        }
                        if (price > maxPrice) {
                            maxPrice = price;
                            maxProduct = productName;
                        }
                    }
                }
            });
        }
        
        const savings = maxPrice > 0 ? ((maxPrice - minPrice) / maxPrice * 100).toFixed(1) : 0;
        
        resultsDiv.innerHTML = `
            <div class="lab-result-item">
                <strong>💰 Price Analysis</strong>
            </div>
            <div class="lab-result-item">
                <strong>Best Deal:</strong> ${minProduct}<br>
                Only ₹${minPrice !== Infinity ? minPrice.toFixed(2) : 'N/A'}!
            </div>
            <div class="lab-result-item">
                <strong>Premium Option:</strong> ${maxProduct}<br>
                ₹${maxPrice > 0 ? maxPrice.toFixed(2) : 'N/A'}
            </div>
            <div class="lab-result-item">
                <strong>Potential Savings:</strong> Save up to ${savings}%!
            </div>
            <div class="lab-result-item">
                <strong>Lab Tip:</strong> Best value products highlighted! ⭐
            </div>
        `;
    }, 2000);
}
