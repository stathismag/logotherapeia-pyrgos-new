# Create the complete website structure for the logotherapy center
import os

# Create the main directory structure
os.makedirs("logotherapeia-website/assets/css", exist_ok=True)
os.makedirs("logotherapeia-website/assets/js", exist_ok=True)
os.makedirs("logotherapeia-website/assets/images", exist_ok=True)
os.makedirs("logotherapeia-website/assets/fonts", exist_ok=True)

# Create the main HTML file
html_content = '''<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Εξέλιξις - Κέντρο Λογοθεραπείας και Ειδικής Αγωγής στην Κέρκυρα</title>
    <meta name="description" content="Λογοθεραπεία και Φωνοθεραπεία στην Κέρκυρα. Το κέντρο μας είναι ένας σύγχρονος και κατάλληλα διαμορφωμένος χώρος για θεραπείες παιδιών και ενηλίκων.">
    <meta name="keywords" content="λογοθεραπεία, φωνοθεραπεία, Κέρκυρα, ειδική αγωγή, αυτισμός, μαθησιακές δυσκολίες">
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link rel="stylesheet" href="assets/css/style.css">
    
    <!-- Responsive Voice Text-to-Speech -->
    <script src="https://code.responsivevoice.org/responsivevoice.js?key=YOUR_KEY_HERE"></script>
</head>
<body>
    <!-- Header -->
    <header class="header">
        <div class="container">
            <div class="header-top">
                <div class="contact-info">
                    <span><i class="fas fa-phone"></i> 26610 43003 | 6987247127</span>
                    <span><i class="fas fa-envelope"></i> info@logotherapeiakerkyra.gr</span>
                </div>
                <div class="social-links">
                    <a href="https://www.instagram.com/exelixiskerkyra/" target="_blank"><i class="fab fa-instagram"></i></a>
                    <a href="#" target="_blank"><i class="fab fa-facebook"></i></a>
                </div>
            </div>
            
            <nav class="navbar">
                <div class="logo">
                    <h1>Εξέλιξις</h1>
                    <p>Κέντρο Λογοθεραπείας και Ειδικής Αγωγής</p>
                </div>
                
                <ul class="nav-menu" id="nav-menu">
                    <li><a href="#home" class="nav-link active">Αρχική</a></li>
                    <li><a href="#services" class="nav-link">Υπηρεσίες</a></li>
                    <li><a href="#about" class="nav-link">Σχετικά</a></li>
                    <li><a href="#articles" class="nav-link">Άρθρα</a></li>
                    <li><a href="#gallery" class="nav-link">Χώρος</a></li>
                    <li><a href="#contact" class="nav-link">Επικοινωνία</a></li>
                </ul>
                
                <div class="hamburger" id="hamburger">
                    <span class="bar"></span>
                    <span class="bar"></span>
                    <span class="bar"></span>
                </div>
            </nav>
        </div>
    </header>

    <!-- Hero Section -->
    <section id="home" class="hero">
        <div class="hero-content">
            <div class="container">
                <div class="hero-text">
                    <h1>Εξέλιξις</h1>
                    <h2>Κέντρο Λογοθεραπείας και Ειδικής Αγωγής</h2>
                    <p>Επιστημονική υπεύθυνη: <strong>Κωνστάντη Σπ. Αναστασία</strong><br>
                    Λογοθεραπεύτρια – Φωνοθεραπεύτρια</p>
                    <div class="hero-buttons">
                        <a href="#contact" class="btn btn-primary">Επικοινωνία</a>
                        <a href="#services" class="btn btn-secondary">Υπηρεσίες</a>
                    </div>
                </div>
            </div>
        </div>
        <div class="hero-overlay"></div>
    </section>

    <!-- Services Section -->
    <section id="services" class="services">
        <div class="container">
            <div class="section-header">
                <h2>Οι Υπηρεσίες μας</h2>
                <p>Προσφέρουμε εξειδικευμένες θεραπείες για παιδιά και ενήλικες</p>
            </div>
            
            <div class="services-grid">
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-child"></i>
                    </div>
                    <h3>Φωνοθεραπεία σε παιδιά</h3>
                    <p>Εξειδικευμένη φωνοθεραπεία για παιδιά με διαταραχές φωνής, ομιλίας και επικοινωνίας.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-user"></i>
                    </div>
                    <h3>Λογοθεραπεία σε Ενήλικες</h3>
                    <p>Θεραπευτικές προσεγγίσεις για ενήλικες με διαταραχές λόγου και επικοινωνίας.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-microphone"></i>
                    </div>
                    <h3>Φωνοθεραπεία σε Ενήλικες</h3>
                    <p>Αποκατάσταση φωνητικών προβλημάτων και βελτίωση της ποιότητας φωνής.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-graduation-cap"></i>
                    </div>
                    <h3>Ειδική Αγωγή</h3>
                    <p>Εκπαιδευτικές και θεραπευτικές παρεμβάσεις για άτομα με ειδικές ανάγκες.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-puzzle-piece"></i>
                    </div>
                    <h3>Αυτισμός</h3>
                    <p>Εξειδικευμένες θεραπείες για άτομα στο φάσμα του αυτισμού.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-comments"></i>
                    </div>
                    <h3>Καθυστέρηση Ανάπτυξης Λόγου</h3>
                    <p>Θεραπευτικές παρεμβάσεις για την ανάπτυξη των γλωσσικών ικανοτήτων.</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-book"></i>
                    </div>
                    <h3>Μαθησιακές Δυσκολίες</h3>
                    <p>Εκπαιδευτική στήριξη και θεραπευτικές προσεγγίσεις για μαθησιακές δυσκολίες.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- About Section -->
    <section id="about" class="about">
        <div class="container">
            <div class="section-header">
                <h2>Σχετικά με το Κέντρο</h2>
            </div>
            
            <div class="about-content">
                <div class="about-text">
                    <p>Το κέντρο μας είναι ένας σύγχρονος και ειδικά διαμορφωμένος χώρος, για θεραπείες παιδιών και ενηλίκων. Διαθέτουμε πολλές αίθουσες, ώστε οι θεραπείες να προσαρμόζονται αποτελεσματικά στην ηλικία και στις ανάγκες του κάθε ατόμου.</p>
                    
                    <p>Αρχικά, πραγματοποιείται εκτενής αξιολόγηση των ικανοτήτων του ατόμου, ώστε να μπορέσει να διαμορφωθεί εξατομικευμένο πλάνο αποκατάστασης, το οποίο θα σέβεται απόλυτα τις ανάγκες του παιδιού ή του ενήλικα.</p>
                    
                    <div class="highlight-box">
                        <p><strong>Η συνεχής επιμόρφωση και κατάρτιση σε συνδυασμό με την εφαρμογή των πιο σύγχρονων θεραπευτικών προσεγγίσεων ενισχύουν τους στόχους μας, δηλαδή την ανάπτυξη του ανώτερου δυνατού επιπέδου επικοινωνίας και λειτουργικότητας για κάθε άτομο ξεχωριστά.</strong></p>
                    </div>
                    
                    <p>Επιπλέον, συνεργαζόμαστε με καταξιωμένους εξωτερικούς επιστήμονες όλων των ειδικοτήτων όπως ψυχολόγο, εργοθεραπευτή, φυσικοθεραπευτή, ειδικό παιδαγωγό, λογοθεραπευτή, παιδίατρο, ωτορινολαρυγγολόγο, νευρολόγο, ειδικό παιδαγωγό και νοσηλευτή.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Articles Section -->
    <section id="articles" class="articles">
        <div class="container">
            <div class="section-header">
                <h2>Τελευταία Νέα και Άρθρα</h2>
                <p>Ενημερωθείτε για τα πιο πρόσφατα θέματα στη λογοθεραπεία και ειδική αγωγή</p>
            </div>
            
            <div class="articles-grid">
                <article class="article-card">
                    <div class="article-content">
                        <h3>Αυτισμός - Διαγνωστικά Κριτήρια</h3>
                        <p>Ο όρος Αυτισμός προέρχεται από τη λέξη "εαυτός" και υποδηλώνει την εσωστρέφεια και την απομόνωση ενός ατόμου στον εαυτό του...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
                
                <article class="article-card">
                    <div class="article-content">
                        <h3>Διαταραχές Άρθρωσης</h3>
                        <p>Με τον όρο διαταραχές άρθρωσης αναφερόμαστε στις δυσκολίες που σχετίζονται με την παραγωγή των ήχων της ομιλίας...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
                
                <article class="article-card">
                    <div class="article-content">
                        <h3>Ανάπτυξη Λόγου στα Παιδιά</h3>
                        <p>Το παιδί ξεδιπλώνει τις γλωσσικές ικανότητες του με το χρόνο. Όλα τα παιδιά είναι διαφορετικά μεταξύ τους...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
                
                <article class="article-card">
                    <div class="article-content">
                        <h3>Βραχνάδα στην Φωνή Ενηλίκων</h3>
                        <p>Δεν είναι λίγοι εκείνοι οι ενήλικες που παραπονιούνται συχνά για βραχνάδα στην φωνή...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
                
                <article class="article-card">
                    <div class="article-content">
                        <h3>Διαταραχή Ακουστικής Επεξεργασίας</h3>
                        <p>Ως Διαταραχή Ακουστικής Επεξεργασίας (ΔΑΕ) ορίζουμε την αδυναμία που έχει ένα άτομο να διαφοροποιήσει...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
                
                <article class="article-card">
                    <div class="article-content">
                        <h3>Τραυλισμός</h3>
                        <p>Ο τραυλισμός είναι η διαταραχή της φυσιολογικής ροής της ομιλίας του ατόμου...</p>
                        <a href="#" class="read-more">Διαβάστε περισσότερα</a>
                    </div>
                </article>
            </div>
        </div>
    </section>

    <!-- Gallery Section -->
    <section id="gallery" class="gallery">
        <div class="container">
            <div class="section-header">
                <h2>Εξέλιξις - Ο χώρος μας</h2>
                <p>Δείτε τον σύγχρονο και ειδικά διαμορφωμένο χώρο μας</p>
            </div>
            
            <div class="gallery-grid">
                <div class="gallery-item">
                    <div class="gallery-placeholder">
                        <i class="fas fa-image"></i>
                        <p>Κύρια αίθουσα θεραπείας</p>
                    </div>
                </div>
                <div class="gallery-item">
                    <div class="gallery-placeholder">
                        <i class="fas fa-image"></i>
                        <p>Χώρος παιδικής θεραπείας</p>
                    </div>
                </div>
                <div class="gallery-item">
                    <div class="gallery-placeholder">
                        <i class="fas fa-image"></i>
                        <p>Αίθουσα αξιολόγησης</p>
                    </div>
                </div>
                <div class="gallery-item">
                    <div class="gallery-placeholder">
                        <i class="fas fa-image"></i>
                        <p>Υποδοχή κέντρου</p>
                    </div>
                </div>
            </div>
            
            <div class="instagram-feed">
                <h3>Instagram Feed</h3>
                <p>Ακολουθήστε μας στο <a href="https://www.instagram.com/exelixiskerkyra/" target="_blank">@exelixiskerkyra</a></p>
            </div>
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="contact">
        <div class="container">
            <div class="section-header">
                <h2>Επικοινωνία</h2>
                <p>Επικοινωνήστε μαζί μας για περισσότερες πληροφορίες</p>
            </div>
            
            <div class="contact-content">
                <div class="contact-info">
                    <div class="contact-item">
                        <div class="contact-icon">
                            <i class="fas fa-map-marker-alt"></i>
                        </div>
                        <div class="contact-details">
                            <h3>Τοποθεσία</h3>
                            <p>Σπύρου Γαρδικιώτη 13<br>
                            (πλησίον εκκλησίας Αγίου Γεωργίου)<br>
                            Περιοχή Μαντούκι, 49100 Κέρκυρα</p>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="contact-icon">
                            <i class="fas fa-phone"></i>
                        </div>
                        <div class="contact-details">
                            <h3>Τηλέφωνα</h3>
                            <p>26610 43003<br>
                            6987247127</p>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="contact-icon">
                            <i class="fas fa-envelope"></i>
                        </div>
                        <div class="contact-details">
                            <h3>Email</h3>
                            <p>info@logotherapeiakerkyra.gr</p>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="contact-icon">
                            <i class="fas fa-clock"></i>
                        </div>
                        <div class="contact-details">
                            <h3>Ώρες Λειτουργίας</h3>
                            <p>Δευτέρα - Παρασκευή: 9:00 - 20:00<br>
                            Σάββατο: 9:00 - 14:00<br>
                            Κυριακή: Κλειστά</p>
                        </div>
                    </div>
                </div>
                
                <div class="contact-form">
                    <form id="contactForm">
                        <div class="form-group">
                            <input type="text" id="name" name="name" placeholder="Όνομα *" required>
                        </div>
                        <div class="form-group">
                            <input type="email" id="email" name="email" placeholder="Email *" required>
                        </div>
                        <div class="form-group">
                            <input type="tel" id="phone" name="phone" placeholder="Τηλέφωνο">
                        </div>
                        <div class="form-group">
                            <textarea id="message" name="message" rows="5" placeholder="Μήνυμα *" required></textarea>
                        </div>
                        <button type="submit" class="btn btn-primary">Αποστολή Μηνύματος</button>
                    </form>
                </div>
            </div>
            
            <div class="map-container">
                <div class="map-placeholder">
                    <i class="fas fa-map"></i>
                    <p>Χάρτης θα φορτωθεί εδώ</p>
                    <small>Σπύρου Γαρδικιώτη 13, Κέρκυρα</small>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>Εξέλιξις</h3>
                    <p>Κέντρο Λογοθεραπείας και Ειδικής Αγωγής στην Κέρκυρα</p>
                    <p><strong>Επιστημονική Υπεύθυνη:</strong><br>
                    Κωνστάντη Σπ. Αναστασία<br>
                    Λογοθεραπεύτρια – Φωνοθεραπεύτρια</p>
                </div>
                
                <div class="footer-section">
                    <h3>Επικοινωνία</h3>
                    <p><i class="fas fa-map-marker-alt"></i> Σπύρου Γαρδικιώτη 13, Κέρκυρα</p>
                    <p><i class="fas fa-phone"></i> 26610 43003 | 6987247127</p>
                    <p><i class="fas fa-envelope"></i> info@logotherapeiakerkyra.gr</p>
                </div>
                
                <div class="footer-section">
                    <h3>Υπηρεσίες</h3>
                    <ul>
                        <li>Λογοθεραπεία</li>
                        <li>Φωνοθεραπεία</li>
                        <li>Ειδική Αγωγή</li>
                        <li>Θεραπεία Αυτισμού</li>
                        <li>Μαθησιακές Δυσκολίες</li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h3>Ακολουθήστε μας</h3>
                    <div class="social-links">
                        <a href="https://www.instagram.com/exelixiskerkyra/" target="_blank"><i class="fab fa-instagram"></i></a>
                        <a href="#" target="_blank"><i class="fab fa-facebook"></i></a>
                    </div>
                    
                    <div class="accessibility-tools">
                        <button id="text-to-speech" class="accessibility-btn" title="Ανάγνωση κειμένου">
                            <i class="fas fa-volume-up"></i>
                        </button>
                        <button id="increase-font" class="accessibility-btn" title="Μεγαλύτερα γράμματα">
                            <i class="fas fa-plus"></i> A
                        </button>
                        <button id="decrease-font" class="accessibility-btn" title="Μικρότερα γράμματα">
                            <i class="fas fa-minus"></i> A
                        </button>
                    </div>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2025 Εξέλιξις - Κέντρο Λογοθεραπείας και Ειδικής Αγωγής. Όλα τα δικαιώματα κατοχυρωμένα.</p>
            </div>
        </div>
    </footer>

    <!-- Mobile Menu Toggle -->
    <script src="assets/js/script.js"></script>
</body>
</html>'''

# Write the HTML file
with open("logotherapeia-website/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Created index.html successfully!")