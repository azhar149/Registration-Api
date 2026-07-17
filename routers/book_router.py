from fastapi import APIRouter,HTTPException,status
from database import supabase
from models.book_models import(
    BookCreate,
    BookPatch,
    BookUpdate,
    BookResponse,
    BookActionResponse
)
router=APIRouter(
    prefix='/books',
    tags=["Books"]
)
@router.get(
    "",
    response_model=list[BookResponse],
    status_code=status.HTTP_200_OK
)
def get_books():
    try:
        response=(
            supabase
            .table("books")
            .select("*")
            .execute()
        )
    except Exception as error:
        print("GET request error:",error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable retrive books"
        )
    return response.data

@router.get('/{book_id}',response_model=BookResponse,status_code=status.HTTP_200_OK)
def get_book_by_id(book_id:int):
    try:
        response=(
            supabase
            .table("books")
            .select("*")
            .eq("id",book_id)
            .execute()
        )
    except Exception as error:
        print("GET /book/book_id error:",error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retirive book"
        )
    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detaail="Book not found"
        )
    return response.data[0]

@router.post(
"",response_model=BookActionResponse,status_code=status.HTTP_201_CREATED
)
def create_book(book: BookCreate):
    book_data=book.model_dump()
    try:
        response=(
            supabase
            .table("books")
            .insert(book_data)
            .select("*")
            .execute()
        )
    except Exception as error:
        print("POST request error:",error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create book"
        )
    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create book"
        )
    return {"message": "Book created successfully", "book": response.data[0]}

@router.put(
    
    "/{book_id}",
    response_model=BookActionResponse,
    status_code=status.HTTP_200_OK
)
def update_book(book_id:int,book:BookUpdate):
    book_data=book.model_dump()
    try:
        response=(
            supabase
            .table("books")
            .update(book_data)
            .eq("id",book_id)
            .select("*")
            .execute()
        )
    except Exception as error:
        print("PUT request error:",error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update book"
        )
    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return {"message": "Book updated successfully", "book": response.data[0]}
@router.patch(
    "/{book_id}",
    response_model=BookActionResponse,
    status_code=status.HTTP_200_OK
)
def patch_book(book_id:int,book:BookPatch):
    book_data=book.model_dump(exclude_unset=True,exclude_none=True)
    if not book_data:
        raise HTTPException(
            status_code=status.HTTP_404_BAD_REQUEST,
            detail="any one field is required to update the book"
        )

    try:
        response=(
            supabase
            .table("books")
            .update(book_data)
            .eq("id",book_id)
            .select("*")
            .execute()
        )
    except Exception as error:
        print("PATCH request error:",error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update book"
        )
    if not response.data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return {"message": "Book updated successfully", "book": response.data[0]}