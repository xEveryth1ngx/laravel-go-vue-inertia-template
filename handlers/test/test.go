package test

import "go.laravel.com/web"

type TestData struct {
	Value int32
}

func Show(r *web.Request) *web.Response {
	return web.View("test.show", TestData{Value: 23})
}
