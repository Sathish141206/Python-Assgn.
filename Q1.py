def generate_invites(guest_list, event_details):
    result = {}         # output dictionary with emails as keys and invitation card as the value
    
    border = '*' * 50   # top and bottom borders
    width = 46          # width provided for the text
    
    # function for proper alignment of text in a line
    def make_line(text=''):
        # Truncate if the length exceeds the limit
        if len(text) > width:
            text = text[:width - 3] + '...'
        centered = text.center(width)
        return f'* {centered} *'
    
    for guest in guest_list:
        name = guest['Name'].strip()
        affiliation = guest['Affiliation'].strip()
        email = guest['Email'].strip()
        
        lines = [
            border,
            make_line('Saraswati Puja Invitation'),
            make_line('Utkal Parishad, IIT Kanpur'),
            make_line(),
            make_line(f'Dear {name},'),
            make_line(affiliation),
            make_line(),
            make_line(f"Date: {event_details['Date']}"),
            make_line(f"Venue: {event_details['Venue']}"),
            make_line(f"Schedule: {event_details['Schedule']}"),
            border,
        ]
        
        result[email] = '\n'.join(lines)    # Combining all the lines into the invitation card
    
    return result


# Testing
# guests = [
#     {'Name': 'Sathish', 'Affiliation': 'CSE Dept', 'Email': 'psreddy24@iitk.ac.in'},
#     {'Name': 'Dr. Very Long Name That Definitely Exceeds The Character Limit', 
#      'Affiliation': 'Physics Dept', 'Email': 'dr.long@iitk.ac.in'},
#     {'Name': 'Dr. Very Long Name That Definitely Exceeds The Character Limit', 
#      'Affiliation': 'Dr. Very Long Name That Definitely Exceeds The Character Limit', 'Email': 'email@iitk.ac.in'}
# ]

# details = {
#     'Date': 'Feb 14, 2026', 
#     'Venue': 'Community Hall', 
#     'Schedule': '10:00 AM'
# }

# invites = generate_invites(guests, details)

# for email, card in invites.items():
#     print(f"Value mapped to {email} : ")
#     print(card)
#     print("\n") # Adds space between cards