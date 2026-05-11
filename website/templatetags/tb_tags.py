from django import template

register = template.Library()


@register.filter
def multiply(value, arg):
    try:
        return int(value) * int(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def split(value, delimiter=','):
    return [item.strip() for item in value.split(delimiter) if item.strip()]


@register.filter
def make_list(value):
    return list(str(value))


@register.simple_tag
def get_item(dictionary, key):
    return dictionary.get(key)
