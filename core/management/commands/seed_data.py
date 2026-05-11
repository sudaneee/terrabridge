from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from core.models import SiteSettings, ThemeSettings, SEOSettings, SocialLinks, ImpactStatistic, FAQ
from website.models import HeroSection, AboutSection, VisionMission, CoreValue, TeamMember, Testimonial
from fellowship.models import FellowshipProgram, Cohort
from partnerships.models import PartnerCategory

User = get_user_model()

OK = '[OK]'


class Command(BaseCommand):
    help = 'Seed the database with initial demo data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        if not SiteSettings.objects.exists():
            SiteSettings.objects.create(
                site_name='Terrabridge African Youth Fellowship',
                site_tagline="Engineering Africa's Future",
                contact_email='info@terrabridge.org',
                contact_phone='+234 800 000 0000',
                contact_address='1 Engineering Boulevard',
                contact_city='Lagos',
                contact_country='Nigeria',
                footer_about='An initiative of Tectonics Engineering Group.',
                is_active=True,
            )
            self.stdout.write(f'  {OK} Site settings')

        if not ThemeSettings.objects.exists():
            ThemeSettings.objects.create(
                primary_color='#0B6E4F',
                secondary_color='#1F2937',
                accent_color='#D4A017',
                is_active=True,
            )
            self.stdout.write(f'  {OK} Theme settings')

        if not SEOSettings.objects.exists():
            SEOSettings.objects.create(
                meta_title='Terrabridge African Youth Fellowship',
                meta_description="Engineering Africa's future through innovation and youth development.",
                twitter_site='@terrabridge',
                robots_txt='User-agent: *\nAllow: /\nDisallow: /admin/',
                is_active=True,
            )
            self.stdout.write(f'  {OK} SEO settings')

        if not SocialLinks.objects.exists():
            for i, (name, url, icon) in enumerate([
                ('Twitter / X', 'https://twitter.com/terrabridge', 'bi bi-twitter-x'),
                ('LinkedIn', 'https://linkedin.com/company/terrabridge', 'bi bi-linkedin'),
                ('Instagram', 'https://instagram.com/terrabridge', 'bi bi-instagram'),
                ('YouTube', 'https://youtube.com/@terrabridge', 'bi bi-youtube'),
            ], 1):
                SocialLinks.objects.create(platform=name, url=url, icon_class=icon, order=i)
            self.stdout.write(f'  {OK} Social links')

        if not ImpactStatistic.objects.exists():
            for i, (label, value, suffix) in enumerate([
                ('Fellows Trained', '500', '+'),
                ('Countries', '32', ''),
                ('Publications', '120', '+'),
                ('Partners', '50', '+'),
                ('Laboratories', '8', ''),
                ('Cohorts', '6', ''),
            ], 1):
                ImpactStatistic.objects.create(label=label, value=value, suffix=suffix, order=i)
            self.stdout.write(f'  {OK} Impact statistics')

        if not HeroSection.objects.exists():
            HeroSection.objects.create(
                title="Engineering Africa's Future, Together",
                description="Terrabridge connects Africa's brightest engineering minds with world-class mentors, cutting-edge laboratories, and global networks.",
                cta_primary_text='Apply for Fellowship',
                cta_primary_url='/fellowship/apply/',
                cta_secondary_text='Learn More',
                cta_secondary_url='/about/',
                is_active=True, order=1,
            )
            self.stdout.write(f'  {OK} Hero section')

        if not AboutSection.objects.exists():
            AboutSection.objects.create(
                title="Building Bridges to Africa's Engineering Excellence",
                content='<p>Terrabridge African Youth Fellowship was founded under Tectonics Engineering Group to develop the next generation of African engineering leaders through world-class mentorship, research, and innovation.</p><p>We believe Africa\'s greatest resource is its people. Our program provides fellows with technical training, research facilities, industry networks, and the mentorship needed to drive real change across the continent.</p>',
                is_active=True,
            )
            self.stdout.write(f'  {OK} About section')

        if not VisionMission.objects.exists():
            VisionMission.objects.create(
                vision_title='Our Vision',
                vision_content='<p>A continent where every young African engineer has access to world-class education, mentorship, and the opportunity to build solutions that transform lives.</p>',
                mission_title='Our Mission',
                mission_content='<p>To identify, develop, and connect Africa\'s most promising engineering talent with the knowledge, networks, and platforms needed to drive sustainable development across the continent.</p>',
                values_title='Our Core Values',
                is_active=True,
            )
            self.stdout.write(f'  {OK} Vision & Mission')

        if not CoreValue.objects.exists():
            for i, (title, desc) in enumerate([
                ('Excellence', 'Holding ourselves to the highest standards in research, mentorship, and impact.'),
                ('Innovation', 'Embracing creative approaches to solve Africa\'s most complex challenges.'),
                ('Sustainability', 'Designing solutions with long-term environmental and social impact in mind.'),
                ('Collaboration', 'Believing the greatest breakthroughs happen when brilliant minds work together.'),
                ('Integrity', 'Operating with transparency, ethics, and accountability in all we do.'),
                ('Inclusion', 'Actively seeking diverse perspectives and ensuring equal opportunity for all.'),
            ], 1):
                CoreValue.objects.create(title=title, description=desc, order=i)
            self.stdout.write(f'  {OK} Core values')

        if not TeamMember.objects.exists():
            for i, (name, title, cat) in enumerate([
                ('Dr. Amara Osei', 'Executive Director & Founder', 'leadership'),
                ('Eng. Fatima Al-Rashid', 'Director of Programs', 'leadership'),
                ('Prof. Kwame Asante', 'Chief Research Officer', 'leadership'),
                ('Dr. Nkechi Okonkwo', 'Director of Partnerships', 'leadership'),
                ('Dr. Zara Mensah', 'Academic Advisor', 'advisory'),
                ('Prof. Emeka Nwosu', 'Technology Advisor', 'advisory'),
            ], 1):
                TeamMember.objects.create(name=name, title=title, category=cat, order=i, is_featured=(i <= 4))
            self.stdout.write(f'  {OK} Team members')

        if not Testimonial.objects.exists():
            for i, (name, title, org, country, quote) in enumerate([
                ('Chioma Ezekwesili', 'Mechanical Engineer', 'Terrabridge Fellow 2022', 'Nigeria',
                 'The Terrabridge fellowship completely transformed my career. The mentorship and resources were unparalleled. Within a year I was leading a team of 20 engineers on a major infrastructure project.'),
                ('Kofi Acheampong', 'Renewable Energy Engineer', 'Cohort 2021 Graduate', 'Ghana',
                 'I came with an idea to bring solar energy to rural communities. The fellowship gave me skills and funding connections to build a company now serving 15,000 households.'),
                ('Amina Toure', 'Environmental Engineer', 'Research Fellow', 'Mali',
                 'The research facilities and collaborative environment are world-class. My water purification research has been published in three international journals.'),
                ('Samuel Oduya', 'Software Engineer', 'Cohort 2023 Fellow', 'Kenya',
                 'What sets Terrabridge apart is the genuine commitment to fellow success. They connected me with investors who funded my agritech startup now operating across East Africa.'),
            ], 1):
                Testimonial.objects.create(
                    name=name, title=title, organization=org, country=country,
                    quote=quote, rating=5, is_featured=True, order=i,
                )
            self.stdout.write(f'  {OK} Testimonials')

        if not FAQ.objects.exists():
            for i, (q, a, cat) in enumerate([
                ('Who is eligible to apply?',
                 '<p>African nationals aged 22-35 with at least a Bachelor\'s degree in engineering, science, or technology. Open to graduates, postgraduate students, and early-career professionals.</p>',
                 'Application'),
                ('How long is the program?',
                 '<p>The standard fellowship runs for 12 months with full-time commitment required. Some specialized tracks extend to 18 months.</p>',
                 'Program'),
                ('Is the fellowship paid?',
                 '<p>Yes. Fellows receive a monthly stipend, laboratory access, research resources, and travel allowances. Stipend amounts vary by track.</p>',
                 'Financial'),
                ('What areas does Terrabridge focus on?',
                 '<p>Renewable energy, water and sanitation, sustainable infrastructure, agritech, environmental engineering, smart cities, digital technology, and biomedical engineering.</p>',
                 'General'),
                ('How are fellows selected?',
                 '<p>Selection is a rigorous multi-stage process: application review, written assessments, technical evaluation, and panel interviews. We assess academic excellence, leadership potential, and commitment to African development.</p>',
                 'Application'),
            ], 1):
                FAQ.objects.create(question=q, answer=a, category=cat, order=i)
            self.stdout.write(f'  {OK} FAQs')

        if not FellowshipProgram.objects.exists():
            program = FellowshipProgram.objects.create(
                name='Terrabridge Engineering Excellence Fellowship',
                slug='engineering-excellence',
                short_description="A 12-month intensive program developing Africa's next generation of engineering leaders.",
                description='<p>The Terrabridge Engineering Excellence Fellowship selects Africa\'s most promising engineers and provides an unparalleled 12-month development experience including research, mentorship, stipend, and global networking.</p>',
                duration_months=12,
                stipend_amount=1500,
                stipend_currency='USD',
                eligibility='<p>African nationals aged 22-35 with a minimum Bachelor\'s degree in engineering or related sciences.</p>',
                is_active=True,
            )
            from django.utils import timezone
            import datetime
            now = timezone.now()
            Cohort.objects.create(
                program=program,
                name='Cohort 7 - 2024',
                cohort_number=7,
                year=2024,
                status='accepting',
                application_open=now,
                application_close=now + datetime.timedelta(days=60),
                program_start=(now + datetime.timedelta(days=90)).date(),
                program_end=(now + datetime.timedelta(days=450)).date(),
                max_fellows=30,
                is_active=True,
            )
            self.stdout.write(f'  {OK} Fellowship program & cohort')

        if not PartnerCategory.objects.exists():
            for i, (name, desc) in enumerate([
                ('Academic Institutions', 'Universities and research centers'),
                ('Industry Partners', 'Engineering firms and technology companies'),
                ('Government & Agencies', 'Government bodies and development agencies'),
                ('International Organizations', 'UN agencies, development banks, and NGOs'),
            ], 1):
                PartnerCategory.objects.create(name=name, description=desc, order=i)
            self.stdout.write(f'  {OK} Partner categories')

        if not User.objects.filter(is_superuser=True).exists():
            User.objects.create_superuser(
                email='admin@terrabridge.org',
                username='admin',
                password='Admin@2024!',
                first_name='Admin',
                last_name='Terrabridge',
                role='admin',
            )
            self.stdout.write(f'  {OK} Superuser: admin@terrabridge.org / Admin@2024!')

        self.stdout.write(self.style.SUCCESS('\nDatabase seeded successfully!'))
        self.stdout.write('  Run: python manage.py runserver')
        self.stdout.write('  Admin: http://localhost:8000/admin/')
        self.stdout.write('  Login: admin@terrabridge.org / Admin@2024!')
