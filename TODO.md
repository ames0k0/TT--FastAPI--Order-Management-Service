




```
/src

main
config
services
infra
repositories
schemas
models
dependencies

```



```
/src
    main
    config
    dependencies

    /routers
        auth    :: {register, token}
        orders  :: {, <order_id>, users, users::<user_id>}
    /services
        auth
        orders
    /infra
        db
    /repositories
        auth
        orders
    /schemas
        auth
        orders
    /models
        users
        products
        orders
```