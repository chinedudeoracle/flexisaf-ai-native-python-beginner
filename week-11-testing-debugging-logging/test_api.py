import api_client

def test_search_book_valid_title():
    # 1. ARRANGE: (Set up the data)
    search_title = "the hobbit"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "The Hobbit" in result

def test_search_book_valid_author():
    # 1. ARRANGE: (Set up the data)
    search_title = "the hobbit"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "J.R.R. Tolkien" in result

def test_search_book_valid_publish_year():
    # 1. ARRANGE: (Set up the data)
    search_title = "the hobbit"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert str(1937) in result

def test_search_book_book_not_found():
    # 1. ARRANGE: (Set up the data)
    search_title = "asdfghjkl"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "No books found" in result

def test_search_book_unknown_author():
    # 1. ARRANGE: (Set up the data)
    search_title = "the holy bible"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "Unknown Author" in result

def test_search_book_result():
    # 1. ARRANGE: (Set up the data)
    search_title = "python"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "Learning Python" in result

def test_search_book_with_empty_string():
    # 1. ARRANGE: (Set up the data)
    search_title = ""
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert isinstance(result, str)

def test_search_book_with_special_characters():
    # 1. ARRANGE: (Set up the data)
    search_title = "@#$%^&*!"
    
    # 2. ACT: (Call the function)
    result = api_client.search_book(user_search=search_title)
    
    # 3. ASSERT: (Check the result)
    assert "No books found" in result

