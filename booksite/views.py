"""Pages of rtcbook.org that are not part of the book's text."""
from django.shortcuts import render
from parody_web.views import _resolve_book


def arm_emulator(request):
    """The ARM emulator that the paper computer section (rtcbook.org/yp) links to."""
    book, editions = _resolve_book(request)
    return render(request, "emulator/arm.html", {
        "book": book, "editions": editions,
        "canonical_url": request.build_absolute_uri(request.path)})
