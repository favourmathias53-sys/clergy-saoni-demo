
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Clergy Saoni Properties | Find Your Dream Home</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f7f8fa;
    color: #17243a;
}

header {
    background: #101c32;
    color: white;
    padding: 22px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
}

.logo {
    font-size: 22px;
    font-weight: bold;
    color: #d9b76c;
}

nav a {
    color: white;
    text-decoration: none;
    margin-left: 20px;
    font-size: 14px;
}

.hero {
    min-height: 520px;
    padding: 100px 7%;
    color: white;
    background:
    linear-gradient(90deg, rgba(8,20,38,.92), rgba(8,20,38,.35)),
    url("https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1600&q=85");
    background-position: center;
    background-size: cover;
}

.hero h1 {
    font-size: clamp(35px, 5vw, 60px);
    max-width: 650px;
    line-height: 1.15;
    margin-bottom: 20px;
}

.hero p {
    font-size: 18px;
    line-height: 1.7;
    max-width: 550px;
    margin-bottom: 30px;
}

.btn {
    display: inline-block;
    padding: 15px 27px;
    background: #d9b76c;
    color: #101c32;
    text-decoration: none;
    font-weight: bold;
    border-radius: 4px;
}

.section {
    padding: 70px 7%;
}

.section h2 {
    font-size: 34px;
    margin-bottom: 15px;
}

.subtitle {
    color: #667085;
    margin-bottom: 35px;
    line-height: 1.6;
}

.search {
    background: white;
    padding: 25px;
    margin-top: -40px;
    position: relative;
    width: 86%;
    margin-left: auto;
    margin-right: auto;
    box-shadow: 0 8px 30px #00000012;
    border-radius: 8px;
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
}

.search input, .search select {
    padding: 14px;
    flex: 1;
    min-width: 150px;
    border: 1px solid #ddd;
    border-radius: 4px;
}

.search button {
    background: #101c32;
    color: white;
    border: none;
    padding: 14px 25px;
    cursor: pointer;
    border-radius: 4px;
}

.properties {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 25px;
}

.property {
    background: white;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 5px 20px #0000000d;
}

.property img {
    width: 100%;
    height: 230px;
    object-fit: cover;
}

.property-content {
    padding: 22px;
}

.property h3 {
    margin-bottom: 12px;
}

.price {
    color: #b28b42;
    font-size: 21px;
    font-weight: bold;
    margin: 15px 0;
}

.property p {
    color: #667085;
    line-height: 1.6;
}

.about {
    background: #101c32;
    color: white;
}

.about p {
    max-width: 750px;
    line-height: 1.9;
    color: #d5dbe5;
    margin-top: 20px;
}

.services {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}

.service {
    background: white;
    padding: 30px;
    border-radius: 6px;
    border-bottom: 3px solid #d9b76c;
}

.service h3 {
    margin-bottom: 12px;
}

.service p {
    color: #667085;
    line-height: 1.6;
}

.contact {
    background: #eaeef4;
    text-align: center;
}

.contact p {
    margin: 15px 0 25px;
    line-height: 1.7;
}

footer {
    background: #101c32;
    color: white;
    text-align: center;
    padding: 25px;
    font-size: 13px;
}

@media(max-width: 600px) {
    header {
        justify-content: center;
        text-align: center;
    }

    nav a {
        margin: 8px;
        display: inline-block;
    }

    .hero {
        padding: 80px 7%;
    }

    .search {
        width: 92%;
    }
}
</style>
</head>

<body>

<header>
    <div class="logo">CLERGY SAONI PROPERTIES</div>
    <nav>
        <a href="#home">Home</a>
        <a href="#properties">Properties</a>
        <a href="#about">About</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section class="hero" id="home">
    <h1>Find a Property.<br>Find Your Future.</h1>
    <p>
        Discover exceptional homes, valuable investments,
        and premium properties in Abuja with Clergy Saoni Properties.
    </p>
    <a href="#properties" class="btn">Explore Properties →</a>
</section>

<div class="search">
    <input type="text" placeholder="Preferred location">
    <select>
        <option>Property Type</option>
        <option>House</option>
        <option>Apartment</option>
        <option>Land</option>
        <option>Duplex</option>
    </select>
    <select>
        <option>Buy or Rent</option>
        <option>For Sale</option>
        <option>For Rent</option>
    </select>
    <button onclick="document.getElementById('properties').scrollIntoView({behavior:'smooth'})">
        Search
    </button>
</div>

<section class="section" id="properties">
    <h2>Featured Properties</h2>
    <p class="subtitle">Explore some of the property styles available to our clients.</p>

    <div class="properties">

        <div class="property">
            <img src="https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=900&q=80">
            <div class="property-content">
                <h3>Luxury Contemporary Residence</h3>
                <p>Spacious home · Modern architecture · Abuja</p>
                <div class="price">Price on Request</div>
                <a class="btn" href="#contact">Make an Enquiry</a>
            </div>
        </div>

        <div class="property">
            <img src="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=900&q=80">
            <div class="property-content">
                <h3>Premium Modern Apartment</h3>
                <p>Elegant interiors · Comfortable living · Abuja</p>
                <div class="price">Price on Request</div>
                <a class="btn" href="#contact">Make an Enquiry</a>
            </div>
        </div>

        <div class="property">
            <img src="https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?auto=format&fit=crop&w=900&q=80">
            <div class="property-content">
                <h3>Exclusive Family Home</h3>
                <p>Private residence · Spacious design · Abuja</p>
                <div class="price">Price on Request</div>
                <a class="btn" href="#contact">Make an Enquiry</a>
            </div>
        </div>

    </div>
</section>

<section class="section about" id="about">
    <h2>Your Property Journey, Made Easier.</h2>
    <p>
        At Clergy Saoni Properties, we believe finding the right property
        should be a smooth and rewarding experience. We listen to your needs,
        understand your preferences, and help you explore suitable property
        opportunities with professional guidance and care.
    </p>
</section>

<style>
.reviews-section {
    background: #ffffff;
    text-align: center;
}

.review-rating {
    margin: 20px auto 35px;
}

.review-rating .score {
    font-size: 48px;
    font-weight: bold;
    color: #101c32;
}

.review-rating .stars {
    color: #d9b76c;
    font-size: 25px;
    letter-spacing: 4px;
}

.review-rating p {
    color: #667085;
    margin-top: 8px;
}

.review-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 24px;
    text-align: left;
}

.review-card {
    background: #f7f8fa;
    padding: 30px;
    border-radius: 8px;
    border-top: 4px solid #d9b76c;
}

.review-card .stars {
    color: #d9b76c;
    font-size: 20px;
    margin-bottom: 18px;
}

.review-card p {
    color: #4b5563;
    line-height: 1.8;
    margin-bottom: 22px;
}

.review-card h3 {
    color: #101c32;
    font-size: 16px;
}

.review-card small {
    color: #8a94a6;
}

.google-label {
    display: inline-block;
    margin-top: 25px;
    color: #667085;
    font-size: 13px;
}
</style>

<section class="section reviews-section" id="reviews">

    <h2>What Our Clients Say</h2>

    <p class="subtitle">
        The satisfaction of our clients is at the heart of everything we do.
    </p>

    <div class="review-rating">
        <div class="score">4.7/5</div>
        <div class="stars">★★★★★</div>
        <p>Based on 10 Google reviews</p>
    </div>

    <div class="review-grid">

        <div class="review-card">
            <div class="stars">★★★★★</div>
            <p>
                "They showed me clean, well-managed properties in good
                locations. They understand what their clients want and
                deliver accordingly. Kudos guys!"
            </p>
            <h3>Chiamaka Dominics</h3>
            <small>Google Review · 8 months ago</small>
        </div>

        <div class="review-card">
            <div class="stars">★★★★★</div>
            <p>
                "They listened to exactly what I wanted and didn't waste
                my time showing irrelevant properties. Their
                professionalism is top-notch. 100% recommend."
            </p>
            <h3>Glory Ihueze</h3>
            <small>Google Review · 8 months ago</small>
        </div>

        <div class="review-card">
            <div class="stars">★★★★★</div>
            <p>
                "Very reliable team. They delivered exactly what they
                promised and kept me informed throughout the process."
            </p>
            <h3>Anjorin Adeola</h3>
            <small>Google Review · 8 months ago</small>
        </div>

    </div>

    <span class="google-label">
        Customer feedback sourced from the company's Google Business Profile.
    </span>

</section>


<section class="section">
    <h2>What We Do</h2>
    <p class="subtitle">Property solutions tailored to your needs.</p>

    <div class="services">
        <div class="service">
            <h3>Property Sales</h3>
            <p>Explore residential and investment property opportunities.</p>
        </div>
        <div class="service">
            <h3>Property Rentals</h3>
            <p>Find accommodation suited to your lifestyle and budget.</p>
        </div>
        <div class="service">
            <h3>Real Estate Investment</h3>
            <p>Get guidance when exploring property investment options.</p>
        </div>
        <div class="service">
            <h3>Property Consultancy</h3>
            <p>Professional support throughout your property search.</p>
        </div>
    </div>
</section>

<section class="section contact" id="contact">
    <h2>Let's Find Your Next Property</h2>
    <p>Tell us what you're looking for. Our team is ready to assist you.</p>
    <a class="btn" href="https://wa.me/2349138937641?text=Hello%20Clergy%20Saoni%20Properties%2C%20I%20am%20interested%20in%20your%20properties." target="_blank">
        Chat With Us on WhatsApp
    </a>
    <p>Call: 0913 893 7641</p>
    <p>Wuse 2, Abuja, Nigeria</p>
</section>

<footer>
    © 2026 Clergy Saoni Properties. All Rights Reserved.
    <br><br>
    Website concept designed for presentation purposes.
</footer>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)
