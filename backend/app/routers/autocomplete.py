# app/routers/autocomplete.py
from fastapi import APIRouter
from app.schemas import AutocompleteRequest, AutocompleteResponse

router = APIRouter(prefix="/autocomplete", tags=["autocomplete"])

@router.post("/", response_model=AutocompleteResponse)
async def autocomplete(req: AutocompleteRequest):
    code = req.code
    pos = req.cursorPosition
    lang = req.language.lower()

    # Take the token before cursor for simple heuristics
    prefix = code[:pos]
    suggestion = "# TODO: implement"

    if lang == "python":
        if prefix.endswith("def "):
            suggestion = "my_function(arg1, arg2):\n    pass"
        elif prefix.endswith("print("):
            suggestion = "\"Hello\""
        elif prefix.rstrip().endswith(":"):
            suggestion = "\n    pass"
        else:
            # small heuristic: if last line starts with 'for ' suggest simple loop
            last_line = prefix.split("\n")[-1].strip()
            if last_line.startswith("for "):
                suggestion = ":\n    pass"
            else:
                suggestion = "# TODO: implement"

    # return suggestion with replaceStart/end placeholders (cursor-based)
    return AutocompleteResponse(suggestion=suggestion, replaceStart=pos, replaceEnd=pos)
