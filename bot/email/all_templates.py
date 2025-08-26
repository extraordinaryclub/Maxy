"""Complete collection of email templates for all categories."""

from typing import List, Dict, Any

def get_complete_template_collection() -> List[Dict[str, Any]]:
    """Get the complete collection of email templates for all categories."""
    
    templates = []
    
    # JUDGES TEMPLATES (6 templates)
    templates.extend([
        {
            'category': 'judges',
            'name': 'initial-invite',
            'subject': 'Judge Invitation: {event_name} - {date}',
            'body': '''Dear {name},

We would be honored to have you serve as a judge for {event_name}, taking place on {date} at {location}.

As a respected expert in your field, your insights would be invaluable in evaluating the innovative projects our participants will create. The event will feature multiple tracks with a total prize pool of {prize_pool}.

Event Details:
• Date: {date}
• Location: {location}
• Duration: {duration}
• Judging Time: 4-6 hours

We will provide meals, networking opportunities, and recognition as an official judge.

Please let us know if you're available by replying to {contact_email}.

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'judges',
            'name': 'follow-up',
            'subject': 'Follow-up: Judge Invitation for {event_name}',
            'body': '''Hi {name},

Following up on our invitation for you to judge {event_name} on {date}.

We'd love your expertise to help evaluate the amazing projects our participants will build. The time commitment is just {duration}.

Questions about the format or logistics? Contact me at {contact_email}.

Would you be interested in joining us as a judge?

Best regards,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'judges',
            'name': 'confirmation',
            'subject': 'Confirmed: Judge Details for {event_name}',
            'body': '''Dear {name},

Thank you for confirming your participation as a judge for {event_name}!

Event Details:
• Date: {date}
• Time: {time}
• Location: {location}
• Check-in: 30 minutes before judging
• Duration: {duration}

What to Expect:
• Welcome meal with other judges
• Brief orientation on judging criteria
• Project demonstrations (5-7 minutes each)
• Deliberation session
• Awards ceremony

We'll send the detailed judging rubric 24 hours before the event.

Looking forward to seeing you at {event_name}!

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'judges',
            'name': 'eb1-o1-angle',
            'subject': 'Judging Opportunity: Strengthen Your EB-1/O-1 Profile',
            'body': '''Dear {name},

We'd like to invite you to judge {event_name}, an opportunity that could strengthen your EB-1 or O-1 visa application profile.

As a judge, you would:
• Demonstrate sustained acclaim in your field
• Show evidence of evaluating others' work
• Build documentation of community contributions
• Network with distinguished professionals

This provides concrete evidence of extraordinary ability - key for EB-1A or O-1 applications.

Event: {date} at {location}
Time Commitment: {duration}

We'll provide a detailed recommendation letter for your immigration attorney.

Interested? Reply to {contact_email}.

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'judges',
            'name': 'thank-you',
            'subject': 'Thank You for Judging {event_name}!',
            'body': '''Dear {name},

Thank you for being an outstanding judge at {event_name}! Your expertise was invaluable.

Event Highlights:
• {participants} participants
• Incredible projects and innovations
• Your feedback inspired many developers

We've prepared:
• Official judge certificate (attached)
• Event photos
• Summary of winning projects

We hope you enjoyed the experience and would love to have you back for future events!

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'judges',
            'name': 'future-collab',
            'subject': 'Future Collaboration Opportunities',
            'body': '''Hi {name},

It was fantastic having you as a judge at {event_name}! We'd love to explore more collaboration opportunities.

Upcoming Opportunities:
• Mentor for our next hackathon
• Speaker for our tech talk series
• Advisory board member
• Workshop facilitator

Would any of these interest you? Let's schedule a brief call to discuss.

Contact me at {contact_email}.

Looking forward to continuing our partnership!

Best regards,
{organization} Team''',
            'tone': 'casual'
        }
    ])
    
    # SPONSORS TEMPLATES (8 templates)
    templates.extend([
        {
            'category': 'sponsors',
            'name': 'first-touch',
            'subject': 'Partnership Opportunity: {event_name}',
            'body': '''Dear {name},

I'm reaching out to explore a partnership opportunity for {event_name}, taking place on {date} at {location}.

This {duration} hackathon brings together {participants} talented developers and designers, focusing on {theme}.

Why Partner With Us:
• Direct access to pre-screened talent
• Brand exposure to engaged tech community
• Recruitment and networking opportunities
• Showcase innovation leadership

Sponsorship Benefits:
• Logo placement on all materials
• Booth space for representation
• Speaking opportunities
• Access to participant information
• Social media promotion

We have several tiers starting at ${min_sponsorship}. I'd love to discuss a package that aligns with your goals.

Available for a call this week? Contact me at {contact_email}.

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'sponsors',
            'name': 'follow-up',
            'subject': 'Re: Partnership Opportunity - {event_name}',
            'body': '''Hi {name},

Following up on sponsoring {event_name} on {date}.

Quick recap:
• {participants} talented developers
• Focus: {theme}
• Sponsorship: Starting at ${min_sponsorship}

Previous sponsors found great value in recruiting talent and building brand awareness.

Available for a 15-minute call this week?

Best regards,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'sponsors',
            'name': 'package-details',
            'subject': '{event_name} Sponsorship Packages',
            'body': '''Dear {name},

Thank you for your interest in sponsoring {event_name}!

SPONSORSHIP TIERS:

🥇 TITLE SPONSOR - ${title_amount}
• Event naming rights
• Premium booth location
• 10-minute keynote slot
• Logo on all materials
• Access to all participant resumes

🥈 PLATINUM - ${platinum_amount}
• Prominent logo placement
• Premium booth space
• 5-minute speaking opportunity
• Access to participant contacts

🥉 GOLD - ${gold_amount}
• Logo on materials and website
• Standard booth space
• Networking session access

All packages include professional photography and post-event reports.

Which package interests you? Contact me at {contact_email}.

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'sponsors',
            'name': 'discount-custom-deal',
            'subject': 'Special Offer: Custom {event_name} Package',
            'body': '''Hi {name},

Since we're {weeks_until} weeks from {event_name}, I can offer a custom sponsorship package with excellent value.

CUSTOM PACKAGE:
• Investment: ${custom_amount} (20% off standard)
• Logo on all materials
• Booth space for 2 representatives
• 3-minute speaking opportunity
• Access to participant resumes
• Social media promotion

This package normally costs ${original_amount}, available for ${custom_amount} if you confirm by {deadline}.

Interested? Reply or call {phone}.

Best regards,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'sponsors',
            'name': 'closing',
            'subject': 'Final Call: {event_name} - {days_left} Days Left',
            'body': '''Dear {name},

With {days_left} days until {event_name}, this is the final sponsorship opportunity.

Event Status:
• {participants} registered (sold out!)
• Amazing {theme} projects expected
• {judges} expert judges confirmed
• Significant media coverage planned

Last-Minute Package Available:
• Investment: ${last_minute_amount}
• Logo on event materials
• Booth space
• Networking access
• Post-event report

Please confirm by {final_deadline}. Contact me at {contact_email}.

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'sponsors',
            'name': 'payment-reminder',
            'subject': 'Payment Reminder: {event_name} Sponsorship',
            'body': '''Hi {name},

Friendly reminder that your sponsorship payment of ${amount} is due by {payment_deadline}.

Payment Details:
• Package: {package_type}
• Amount: ${amount}
• Invoice #: {invoice_number}
• Due Date: {payment_deadline}

Payment options and details are in your original invoice.

Questions? Contact me at {contact_email}.

Thank you for your partnership!

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'sponsors',
            'name': 'thank-you',
            'subject': 'Thank You for Sponsoring {event_name}!',
            'body': '''Dear {name},

Thank you for being a fantastic sponsor of {event_name}!

Event Highlights:
• {participants} participants
• {projects} innovative projects
• {social_media_reach} social media impressions

Your Impact:
• {booth_visitors} booth visitors
• {social_mentions} social media mentions
• Positive participant feedback
• Great recruitment opportunities

Attached:
• Professional event photos
• Detailed metrics report
• Interested participant contacts

We'd love to have you back for future events!

Best regards,
{organization} Team''',
            'tone': 'formal'
        },
        {
            'category': 'sponsors',
            'name': 're-engagement',
            'subject': 'We Miss You! New Partnership Opportunities',
            'body': '''Hi {name},

It's been a while since {company} sponsored our events, and we miss having you!

Since our last collaboration:
• Hosted {events_since} successful events
• Engaged {participants_total} developers
• Expanded to {new_locations} locations

Upcoming Opportunities:
• {next_event}: {next_event_date}
• Monthly tech talks
• University partnerships
• Innovation challenges

We'd love to discuss new ways to collaborate. Available for a call?

Contact me at {contact_email}.

Looking forward to reconnecting!

Best regards,
{organization} Team''',
            'tone': 'casual'
        }
    ])
    
    # PARTICIPANTS TEMPLATES (8 templates)
    templates.extend([
        {
            'category': 'participants',
            'name': 'confirmation',
            'subject': 'You\'re Registered for {event_name}!',
            'body': '''Hi {name},

Welcome to {event_name}! We're excited to have you join us on {date}.

Event Details:
• Date: {date}
• Time: {time}
• Location: {location}
• Duration: {duration}

What to Bring:
• Laptop and charger
• Government-issued ID
• Enthusiasm and creativity

What We Provide:
• Free meals and snacks
• Mentorship and support
• Prizes and recognition
• Networking opportunities

Check-in starts at {checkin_time}. Can't wait to see what you build!

Questions? Email {contact_email}.

Best,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'participants',
            'name': 'pre-event-reminder',
            'subject': '{event_name} is Tomorrow - Final Details!',
            'body': '''Hi {name},

{event_name} is tomorrow! Here are the final details:

📍 Location: {location}
🕐 Check-in: {checkin_time}
🕑 Start: {start_time}
🕕 End: {end_time}

Don't Forget:
• Laptop and charger
• Government-issued ID
• Comfortable clothes

Schedule:
• Opening: {opening_time}
• Lunch: {lunch_time}
• Submissions: {submission_time}
• Closing: {closing_time}

Parking: {parking_info}
WiFi: {wifi_info}

See you tomorrow!

Best,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'participants',
            'name': 'kickoff',
            'subject': '{event_name} Starts Now - Let\'s Build!',
            'body': '''Hi {name},

{event_name} is officially underway! 🚀

Quick Reminders:
• Project submission deadline: {submission_time}
• Mentors available throughout the event
• Meals: {meal_times}
• WiFi: {wifi_info}

Resources:
• API documentation: {api_docs}
• Design assets: {design_assets}
• Help desk: {help_location}

Remember: Focus on building something you're passionate about. The judges love creativity and innovation!

Good luck and have fun!

Best,
{organization} Team''',
            'tone': 'hype'
        },
        {
            'category': 'participants',
            'name': 'mid-event-update',
            'subject': 'Halfway There! {event_name} Update',
            'body': '''Hi {name},

We're halfway through {event_name} and the energy is incredible!

⏰ Time Check:
• Current time: {current_time}
• Submission deadline: {submission_time}
• Time remaining: {time_remaining}

🍕 Upcoming:
• Dinner: {dinner_time}
• Late-night snacks: {snack_time}
• Mentor office hours: Ongoing

💡 Pro Tips:
• Start preparing your presentation
• Test your project thoroughly
• Don't forget to submit on time!

Keep building amazing things!

Best,
{organization} Team''',
            'tone': 'hype'
        },
        {
            'category': 'participants',
            'name': 'deadline-reminder',
            'subject': '⏰ 2 Hours Left - {event_name} Submission Deadline',
            'body': '''Hi {name},

Only 2 hours left until the {event_name} submission deadline!

⏰ IMPORTANT TIMES:
• Submission deadline: {submission_time}
• Presentation prep: {prep_time}
• Judging begins: {judging_time}

📝 SUBMISSION CHECKLIST:
□ Project uploaded to {submission_platform}
□ Demo video recorded (optional but recommended)
□ Team information complete
□ Project description written

🎯 PRESENTATION TIPS:
• Keep it under 3 minutes
• Focus on the problem you solved
• Show your working demo
• Explain your technical approach

Need help with submission? Find us at {help_location}.

You've got this! Finish strong!

Best,
{organization} Team''',
            'tone': 'hype'
        },
        {
            'category': 'participants',
            'name': 'closing',
            'subject': 'Amazing Work at {event_name}!',
            'body': '''Hi {name},

What an incredible {duration} at {event_name}! You should be proud of what you accomplished.

🎉 Event Wrap-up:
• {total_projects} projects submitted
• Amazing creativity and innovation
• Great collaboration and learning
• Fantastic presentations

🏆 Results announced at: {results_time}
📸 Photos will be available at: {photos_url}
🤝 Stay connected: {community_link}

Whether you win or not, you've gained valuable experience and made great connections.

Thank you for being part of {event_name}!

Best,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'participants',
            'name': 'results',
            'subject': '{event_name} Results - Congratulations!',
            'body': '''Hi {name},

The results are in! Congratulations to all participants of {event_name}.

🏆 WINNERS:
• 1st Place: {first_place}
• 2nd Place: {second_place}
• 3rd Place: {third_place}
• Special Awards: {special_awards}

Every project was impressive and showed incredible creativity!

📱 What's Next:
• Project showcase: {showcase_url}
• Photos: {photos_url}
• Community: {community_link}
• Newsletter: {newsletter_link}

🎯 Opportunities:
• Job/internship connections
• Future event invitations
• Mentorship programs
• Startup resources

Thank you for making {event_name} unforgettable!

Best,
{organization} Team''',
            'tone': 'casual'
        },
        {
            'category': 'participants',
            'name': 'future-invites',
            'subject': 'You\'re Invited: Upcoming Events from {organization}',
            'body': '''Hi {name},

Hope you're still riding the high from {event_name}! We have exciting upcoming events you might enjoy.

🗓️ UPCOMING EVENTS:
• {next_event}: {next_date}
• Monthly meetup: {meetup_date}
• Workshop series: {workshop_date}
• Annual conference: {conference_date}

🎯 OPPORTUNITIES:
• Mentorship programs
• Startup incubator
• Job placement assistance
• Speaking opportunities

As a {event_name} alum, you get:
• Early registration access
• Alumni discount codes
• Priority mentorship matching
• Exclusive networking events

Stay connected:
• Community: {community_link}
• Newsletter: {newsletter_link}
• Social: {social_media}

Looking forward to seeing you at future events!

Best,
{organization} Team''',
            'tone': 'casual'
        }
    ])
    
    return templates

# Additional template categories can be added here...
# This file can be extended with more templates as needed