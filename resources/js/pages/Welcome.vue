<script setup lang="ts">
import { Head } from '@inertiajs/vue3';
import { ref } from 'vue';

defineProps<{ laravelVersion: string }>();

const count = ref(0);
</script>

<template>
    <Head title="Witaj w Laravel Go" />

    <main
        class="flex min-h-screen items-center justify-center bg-[#f7f8f6] p-6 text-[#1b1b18] dark:bg-[#101210] dark:text-[#ededec]"
    >
        <div
            class="w-full max-w-3xl overflow-hidden rounded-2xl border border-black/10 bg-white shadow-xl shadow-black/5 dark:border-white/10 dark:bg-[#191c19]"
        >
            <div class="grid md:grid-cols-[1fr_15rem]">
                <div class="p-8 sm:p-12">
                    <p class="text-sm font-semibold tracking-widest text-emerald-700 uppercase dark:text-emerald-400">
                        Laravel Go + Inertia + Vue
                    </p>
                    <h1 class="mt-5 text-4xl font-semibold tracking-tight sm:text-5xl">Witaj w aplikacji!</h1>
                    <p class="mt-5 max-w-lg leading-relaxed text-neutral-600 dark:text-neutral-400">
                        Ta strona jest komponentem Vue, a jej dane pochodzą z Laravel Go przez Inertię. Możesz zacząć
                        budować tutaj swoją aplikację.
                    </p>
                    <div class="mt-8 flex flex-wrap items-center gap-4">
                        <a
                            href="https://laravel.com/go/docs"
                            target="_blank"
                            rel="noreferrer"
                            class="rounded-lg bg-[#1b1b18] px-5 py-3 text-sm font-medium text-white hover:bg-black dark:bg-white dark:text-black"
                            >Dokumentacja Laravel Go</a
                        >
                        <a
                            href="https://inertiajs.com/docs/v3"
                            target="_blank"
                            rel="noreferrer"
                            class="text-sm font-medium underline underline-offset-4"
                            >Dokumentacja Inertii</a
                        >
                    </div>
                    <p class="mt-8 text-sm text-neutral-500">Laravel Go v{{ laravelVersion }}</p>
                </div>
                <div
                    class="flex flex-col justify-center gap-4 bg-emerald-100 p-8 text-emerald-950 dark:bg-emerald-950 dark:text-emerald-100"
                >
                    <p class="text-sm font-semibold uppercase tracking-wide">Vue działa</p>
                    <p class="text-sm leading-relaxed">Kliknij przycisk, aby sprawdzić reaktywność komponentu.</p>
                    <button
                        type="button"
                        class="rounded-lg bg-emerald-700 px-4 py-3 text-sm font-medium text-white hover:bg-emerald-800"
                        @click="count++"
                    >
                        Kliknięcia: {{ count }}
                    </button>
                </div>
            </div>
        </div>
    </main>
</template>
