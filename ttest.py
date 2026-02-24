<!-- Language: HTML -->
<!DOCTYPE html>
<html lang="en">
<head>  
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OOP & Website Planning Guide</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      margin: 0;
      padding: 0;
      line-height: 1.6;
      background-color: #d65839;
      color: #7c1c1c;
    }
    header {
      background-color: #af4c4c;
      color: white;
      padding: 20px;
      text-align: center;
    }
    nav {
      background-color: #ca5633;
    }
    nav a {
      color: white;
      padding: 14px 20px;
      display: inline-block;
      text-decoration: none;
    }
    nav a:hover {
      background-color: #575757;
    }
    section {
      padding: 20px;
      margin: 10px;
      background-color: white;
      border-radius: 5px;
      box-shadow: 0 0 5px rgba(0,0,0,0.1);
    }
    h2 {
      color: #af704c;
    }
    .accordion {
      cursor: pointer;
      padding: 10px;
      border: 1px solid #ccc;
      border-radius: 3px;
      margin: 5px 0;
      background-color: #f9f9f9;
    }
    .accordion-content {
      display: none;
      padding: 10px;
      border-left: 2px solid #af5b4c;
      margin-bottom: 10px;
    }
  </style>
</head>
<body>

<header>
  <h1>Learn OOP & Website Planning</h1>
</header>

<nav>
  <a href="#oop">OOP Concepts</a>
  <a href="#planning">Website Planning</a>
</nav>

<section id="oop">
  <h2>Object-Oriented Programming (OOP)</h2>
  <div class="accordion">What is OOP?</div>
  <div class="accordion-content">
    OOP is a programming paradigm based on the concept of objects, which contain data and methods. It helps organize and structure code, making it reusable and maintainable.
  </div>

  <div class="accordion">Basic OOP Principles</div>
  <div class="accordion-content">
    <ul>
      <li><strong>Encapsulation:</strong> Bundling data and methods inside objects.</li>
      <li><strong>Inheritance:</strong> Objects can inherit properties and behavior from other objects.</li>
      <li><strong>Polymorphism:</strong> Objects can be treated as instances of their parent class.</li>
      <li><strong>Abstraction:</strong> Hiding complex implementation details and exposing only what is necessary.</li>
    </ul>
  </div>
</section>

<section id="planning">
  <h2>Website Planning Principles</h2>
  <div class="accordion">Step 1: Define Goals</div>
  <div class="accordion-content">
    Determine the website's purpose, target audience, and core functionality before designing or coding.
  </div>

  <div class="accordion">Step 2: Wireframing & Layout</div>
  <div class="accordion-content">
    Sketch or use tools like Figma to create a visual layout of your website structure, navigation, and content placement.
  </div>

  <div class="accordion">Step 3: Development Planning</div>
  <div class="accordion-content">
    Choose the technology stack, frameworks, and coding standards for development, keeping scalability and usability in mind.
  </div>

  <div class="accordion">Step 4: Testing & Feedback</div>
  <div class="accordion-content">
    Test the website for responsiveness, functionality, and accessibility. Gather feedback and iterate accordingly.
  </div>
</section>
  

<script>
// Accordion functionality
const accordions = document.querySelectorAll(".accordion");
accordions.forEach(acc => {
  acc.addEventListener("click", () => {
    const content = acc.nextElementSibling;
    content.style.display = content.style.display === "block" ? "none" : "block";
  });
});
</script>

</body>
</html>




<h2>OOP Learning API</h2>
  <p>This website connects conceptually to an <strong>OOP Learning API</strong> that provides lessons, quizzes, and progress tracking.</p>
  <ul>
    <li><strong>GET /lessons</strong> – Retrieve all OOP lessons</li>
    <li><strong>GET /lessons/{lesson_id}</strong> – Retrieve a specific lesson</li>
    <li><strong>GET /lessons/difficulty/{difficulty}</strong> – Filter lessons by difficulty</li>
    <li><strong>GET /quizzes</strong> – Retrieve all quizzes</li>
    <li><strong>POST /quizzes/{quiz_id}/submit</strong> – Submit quiz answers</li>
    <li><strong>GET /progress/summary</strong> – View learning progress</li>
  </ul>
  <p>This API structure supports object-oriented learning by organizing data into reusable objects such as lessons, quizzes, and answers.</p>
</section><footer>
  <p>OOP Learning Website • Educational Project</p>
</footer></body>

  <div class="accordion">Step 4: Testing & Feedback</div>
  <div class="accordion-content">
    Test the website for responsiveness, functionality, and accessibility. Gather feedback and iterate accordingly.
  </div>
</section>
  

<script>
// Accordion functionality
const accordions = document.querySelectorAll(".accordion");
accordions.forEach(acc => {
  acc.addEventListener("click", () => {
    const content = acc.nextElementSibling;
    content.style.display = content.style.display === "block" ? "none" : "block";
  });
});
</script>

</body>
</html>

