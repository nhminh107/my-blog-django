import random
from django.core.management.base import BaseCommand
from core.models import Category, Post
from faker import Faker

class Command(BaseCommand):
    help = 'Seed database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')
        
        # 1. Create Categories
        categories = [
            {'name': 'C/C++', 'slug': 'c-cpp'},
            {'name': 'Python', 'slug': 'python'},
            {'name': 'DL/ML', 'slug': 'dl-ml'}
        ]
        cat_objects = []
        for cat_data in categories:
            cat, created = Category.objects.get_or_create(name=cat_data['name'], defaults={'slug': cat_data['slug']})
            if created:
                self.stdout.write(f'Created category: {cat_data["name"]}')
            else:
                # Ensure slug custom logic is applied if it was missing or update it
                if not cat.slug:
                    cat.slug = cat_data['slug']
                    cat.save()
            cat_objects.append(cat)
            
        # 2. Create Posts
        fake = Faker()
        
        # Images for variety
        images = [
            'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800&q=80',
            'https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=800&q=80', 
            'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&q=80',
            'https://images.unsplash.com/photo-1587620962725-abab7fe55159?w=800&q=80',
            'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=800&q=80',
            'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&q=80',
        ]

        for i in range(20):
            title = fake.sentence(nb_words=6)
            content = fake.text(max_nb_chars=2000)
            category = random.choice(cat_objects)
            
            # Simple logic to match image vaguely to content if possible, or random
            idx = random.randint(0, len(images) - 1)
            image_url = images[idx]
            
            # Random views
            views = random.randint(10, 5000)

            post = Post.objects.create(
                title=title,
                content=content, 
                image_url=image_url,
                views=views,
                category=category
            )
            self.stdout.write(f'Created post: {title[:30]}... ({category.name})')

        self.stdout.write(self.style.SUCCESS('Successfully seeded data!'))
