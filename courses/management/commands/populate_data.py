from django.core.management.base import BaseCommand
from courses.models import Course, Lesson, Exercise
import json


class Command(BaseCommand):
    help = 'Populate database with sample Python courses'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample Python course...')
        
        # Create course
        course, created = Course.objects.get_or_create(
            title='Python Fundamentals',
            defaults={
                'description': 'Learn the basics of Python programming. This course covers variables, data types, control structures, functions, and more.',
                'difficulty': 'beginner',
                'order': 1,
                'is_published': True
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created course: {course.title}'))
        else:
            self.stdout.write(f'Course already exists: {course.title}')
        
        # Lesson 1: Introduction to Python
        lesson1, created = Lesson.objects.get_or_create(
            course=course,
            order=1,
            defaults={
                'title': 'Introduction to Python',
                'content': '''
                <h3>Welcome to Python!</h3>
                <p>Python is a powerful, easy-to-learn programming language. It's widely used in web development, data science, automation, and more.</p>
                
                <h4>Why Learn Python?</h4>
                <ul>
                    <li>Simple and readable syntax</li>
                    <li>Versatile - used in many domains</li>
                    <li>Large community and extensive libraries</li>
                    <li>Great for beginners and experts alike</li>
                </ul>
                
                <h4>Your First Python Code</h4>
                <p>Let's start with the classic "Hello, World!" program:</p>
                <pre><code>print("Hello, World!")</code></pre>
                
                <p>The <code>print()</code> function displays text to the screen. Try it in the exercise below!</p>
                '''
            }
        )
        
        if created:
            # Exercise 1
            Exercise.objects.create(
                lesson=lesson1,
                order=1,
                title='Hello World',
                description='Write a program that prints "Hello, World!" to the screen.',
                starter_code='# Write your code here\n',
                solution='print("Hello, World!")',
                test_cases=json.dumps([
                    {'input': None, 'expected': 'Hello, World!'}
                ]),
                points=10
            )
            
            # Exercise 2
            Exercise.objects.create(
                lesson=lesson1,
                order=2,
                title='Print Your Name',
                description='Write a program that prints your name.',
                starter_code='# Write your code to print your name\n',
                solution='print("Your Name")',
                test_cases=json.dumps([
                    {'input': None, 'expected': ''}
                ]),
                points=10
            )
        
        # Lesson 2: Variables and Data Types
        lesson2, created = Lesson.objects.get_or_create(
            course=course,
            order=2,
            defaults={
                'title': 'Variables and Data Types',
                'content': '''
                <h3>Variables in Python</h3>
                <p>Variables are containers for storing data values. In Python, you don't need to declare variable types explicitly.</p>
                
                <h4>Creating Variables</h4>
                <pre><code>name = "Alice"
age = 25
height = 5.6
is_student = True</code></pre>
                
                <h4>Basic Data Types</h4>
                <ul>
                    <li><strong>String (str)</strong>: Text data, e.g., <code>"Hello"</code></li>
                    <li><strong>Integer (int)</strong>: Whole numbers, e.g., <code>42</code></li>
                    <li><strong>Float</strong>: Decimal numbers, e.g., <code>3.14</code></li>
                    <li><strong>Boolean (bool)</strong>: True or False values</li>
                </ul>
                
                <h4>Using Variables</h4>
                <pre><code>name = "Bob"
age = 30
print("My name is", name)
print("I am", age, "years old")</code></pre>
                '''
            }
        )
        
        if created:
            Exercise.objects.create(
                lesson=lesson2,
                order=1,
                title='Create Variables',
                description='Create a variable called "message" with the value "Python is awesome!" and print it.',
                starter_code='# Create your variable here\n',
                solution='message = "Python is awesome!"\nprint(message)',
                test_cases=json.dumps([
                    {'input': None, 'expected': 'Python is awesome!'}
                ]),
                points=15
            )
            
            Exercise.objects.create(
                lesson=lesson2,
                order=2,
                title='Math with Variables',
                description='Create two variables: x = 10 and y = 5. Print their sum.',
                starter_code='# Create variables and calculate sum\n',
                solution='x = 10\ny = 5\nprint(x + y)',
                test_cases=json.dumps([
                    {'input': None, 'expected': '15'}
                ]),
                points=15
            )
        
        # Lesson 3: Control Flow
        lesson3, created = Lesson.objects.get_or_create(
            course=course,
            order=3,
            defaults={
                'title': 'Control Flow - If Statements',
                'content': '''
                <h3>Making Decisions in Python</h3>
                <p>Control flow statements let your program make decisions and execute different code based on conditions.</p>
                
                <h4>If Statement</h4>
                <pre><code>age = 18
if age >= 18:
    print("You are an adult")</code></pre>
                
                <h4>If-Else Statement</h4>
                <pre><code>temperature = 25
if temperature > 30:
    print("It's hot!")
else:
    print("It's nice!")</code></pre>
                
                <h4>If-Elif-Else Statement</h4>
                <pre><code>score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C")</code></pre>
                
                <h4>Comparison Operators</h4>
                <ul>
                    <li><code>==</code> Equal to</li>
                    <li><code>!=</code> Not equal to</li>
                    <li><code>&gt;</code> Greater than</li>
                    <li><code>&lt;</code> Less than</li>
                    <li><code>&gt;=</code> Greater than or equal</li>
                    <li><code>&lt;=</code> Less than or equal</li>
                </ul>
                '''
            }
        )
        
        if created:
            Exercise.objects.create(
                lesson=lesson3,
                order=1,
                title='Check Even or Odd',
                description='Write a program that checks if the number 7 is even or odd. Print "Even" or "Odd".',
                starter_code='# Check if 7 is even or odd\nnumber = 7\n',
                solution='number = 7\nif number % 2 == 0:\n    print("Even")\nelse:\n    print("Odd")',
                test_cases=json.dumps([
                    {'input': None, 'expected': 'Odd'}
                ]),
                points=20
            )
            
            Exercise.objects.create(
                lesson=lesson3,
                order=2,
                title='Grade Calculator',
                description='Create a variable score = 75. Print "Pass" if score >= 60, otherwise print "Fail".',
                starter_code='# Grade calculator\nscore = 75\n',
                solution='score = 75\nif score >= 60:\n    print("Pass")\nelse:\n    print("Fail")',
                test_cases=json.dumps([
                    {'input': None, 'expected': 'Pass'}
                ]),
                points=20
            )
        
        self.stdout.write(self.style.SUCCESS('\nSample data populated successfully!'))
        self.stdout.write(f'Course: {course.title}')
        self.stdout.write(f'Lessons: {course.lessons.count()}')
        
        for lesson in course.lessons.all():
            self.stdout.write(f'  - {lesson.title} ({lesson.exercises.count()} exercises)')
