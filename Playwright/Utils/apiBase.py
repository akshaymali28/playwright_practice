from playwright.sync_api import Playwright

ordersPayload = {"orders":[{"country":"India","productOrderedId":"6960eae1c941646b7a8b3ed3"}]}

class APIUtils:

    def get_Token(self, playwright:Playwright):

        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("api/ecom/auth/login",
                                            data={"userEmail":"rahulshetty@gmail.com","userPassword":"Iamking@000"}
                                            )
        assert response.ok
        print(response.json())
        responseBody = response.json()
        return responseBody["token"]



    def createOrder(self, playwright:Playwright):
        token = self.get_Token(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/order/create-order",
                                            data=ordersPayload,
                                            headers={"Authorization": token,
                                                    "content-type": "application/json"
                                                    }
                                            )
        print(response.json())
        response_Body = response.json()
        orderId = response_Body["orders"][0]
        return orderId




