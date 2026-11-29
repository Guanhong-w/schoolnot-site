// 网站显示名集中在这里；ICP 个人备案时如需改名，只改这一处。
export const site = {
  name: 'AI for Everything School',
  shortName: 'schoolnot',
  tagline: '人人都能用 AI 学习与创造 · AI for everyone, every day',
  url: 'https://schoolnot.top',
  nav: [
    { label: 'Kids 每日项目', href: '/kids/', visible: true },
    { label: '成人 · 笔记', href: '/notes/', visible: true },
    // 预留：做好后把 visible 改成 true 并添加对应页面
    { label: '课程', href: '/courses', visible: false },
    { label: '活动', href: '/events', visible: false },
    { label: '比赛', href: '/competitions', visible: false },
    { label: '证书', href: '/certificates', visible: false },
  ],
};
